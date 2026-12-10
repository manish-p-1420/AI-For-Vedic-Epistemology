"""Hybrid retriever: BM25 (FTS5) + Dense (Qdrant) with Reciprocal Rank Fusion.

This module provides the core retrieval API used by the FastAPI backend.
It queries both the SQLite FTS5 index and the Qdrant dense vector store,
then fuses results using Reciprocal Rank Fusion (RRF).

Usage:
    from scripts.retriever import HybridRetriever
    r = HybridRetriever()
    results = r.search("pratyakṣa perception", top_k=10, school_filter="Nyaya")
"""

from __future__ import annotations

import json
import re
import sqlite3
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from indic_transliteration import sanscript
from indic_transliteration.sanscript import transliterate

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "data" / "index" / "vedic_ep.db"
QDRANT_DIR = ROOT / "data" / "index" / "qdrant"
META_PATH = ROOT / "data" / "index" / "embeddings_meta.json"

# RRF constant (standard value from Cormack et al.)
RRF_K = 60

# Default abstention threshold: if best fused score is below this, abstain
DEFAULT_ABSTENTION_THRESHOLD = 0.0163

ENGLISH_STOPWORDS = {
    "what", "is", "the", "of", "in", "and", "how", "does", "as",
    "say", "about", "between", "on", "found", "recite", "complete", "text",
    "according", "to", "for", "all",
    "translate", "entire", "into", "english", "hidden",
    "who", "wrote", "when", "was", "he", "born", "there", "are", "exactly"
}


def expand_anglicised_term(token: str) -> list[str]:
    """Map common English/ASCII phonetic spellings to standard IAST equivalents (C6).
    E.g. 'shabda' -> 'śabda', 'pratyaksha' -> 'pratyakṣa', 'mimamsa' -> 'mīmāṃsā'.
    """
    tok = token.lower()
    variants = {tok}
    # Direct mappings for common philosophical terms
    common_map = {
        "shabda": "śabda", "shabdah": "śabda", "shabdam": "śabda",
        "pratyaksha": "pratyakṣa", "pratyaksham": "pratyakṣa",
        "anuman": "anumāna", "anumana": "anumāna", "anumanam": "anumāna",
        "upaman": "upamāna", "upamana": "upamāna", "upamanam": "upamāna",
        "arthapatti": "arthāpatti", "arthapattih": "arthāpatti",
        "anupalabdhi": "anupalabdhi", "anupalabdhih": "anupalabdhi",
        "mimamsa": "mīmāṃsā", "nyaya": "nyāya", "vaisesika": "vaiśeṣika",
        "pramana": "pramāṇa", "pramanas": "pramāṇa", "pramanam": "pramāṇa",
        "patanjali": "patañjali", "vatsyayana": "vātsyāyana", "kumarila": "kumārila"
    }
    if tok in common_map:
        variants.add(common_map[tok])
    
    # Generic phonetic transforms
    t = tok
    t = t.replace("ksh", "kṣ").replace("sh", "ś").replace("jn", "jñ")
    t = t.replace("aa", "ā").replace("ii", "ī").replace("uu", "ū")
    variants.add(t)
    return list(variants)


def normalise_sanskrit_text(text: str) -> str:
    """Normalize text to Unicode NFC (canonical composition)."""
    return unicodedata.normalize("NFC", text)


@dataclass
class RetrievalResult:
    passage_id: str
    text_id: str
    school: str
    sub_school: str
    title: str
    section_heading: str
    layer: int
    text_iast: str
    text_devanagari: str
    text_slp1: str
    bm25_rank: Optional[int]    # rank in BM25 results (1-based), None if not in BM25
    dense_rank: Optional[int]   # rank in dense results (1-based), None if not in dense
    rrf_score: float            # fused score


class HybridRetriever:
    """Combines BM25 (SQLite FTS5) and dense (Qdrant) retrieval with RRF."""

    def __init__(self, model_name: Optional[str] = None):
        self._conn = sqlite3.connect(str(DB_PATH), check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        self._model = None
        self._qdrant = None
        self._collection = None
        self._model_name = model_name

    def _ensure_dense(self):
        """Lazy-load the embedding model and Qdrant client."""
        if self._model is not None:
            return
        # Set HF offline mode if cached to avoid network latency/timeouts
        import os
        os.environ.setdefault("HF_HUB_OFFLINE", "1")
        from sentence_transformers import SentenceTransformer
        from qdrant_client import QdrantClient

        meta = json.loads(META_PATH.read_text(encoding="utf-8"))
        mname = self._model_name or meta["model_name"]
        self._model = SentenceTransformer(mname)
        try:
            self._qdrant = QdrantClient(path=str(QDRANT_DIR))
        except Exception:
            # If on-disk Qdrant is locked by another running process (e.g. live uvicorn server):
            # open a clean transient snapshot to avoid lock contention
            import tempfile, shutil
            temp_qdrant = Path(tempfile.gettempdir()) / "qdrant_shared_copy"
            try:
                if temp_qdrant.exists():
                    shutil.rmtree(str(temp_qdrant), ignore_errors=True)
                shutil.copytree(str(QDRANT_DIR), str(temp_qdrant), ignore=shutil.ignore_patterns("*.lock"))
                self._qdrant = QdrantClient(path=str(temp_qdrant))
            except Exception:
                self._qdrant = None
        self._collection = meta["collection_name"]

    def _normalise_query(self, query: str) -> dict[str, str]:
        """Produce IAST, Devanagari, and SLP1 versions of the query with Unicode NFC normalisation."""
        query_nfc = normalise_sanskrit_text(query)
        # Heuristic: if the query contains Devanagari, treat it as Devanagari
        has_deva = any("\u0900" <= c <= "\u097F" for c in query_nfc)
        if has_deva:
            iast = transliterate(query_nfc, sanscript.DEVANAGARI, sanscript.IAST)
        else:
            iast = query_nfc  # assume IAST / English
        deva = transliterate(iast, sanscript.IAST, sanscript.DEVANAGARI)
        slp1 = transliterate(iast, sanscript.IAST, sanscript.SLP1)
        return {"iast": normalise_sanskrit_text(iast), "devanagari": normalise_sanskrit_text(deva), "slp1": slp1}

    def _bm25_search(
        self, query: str, top_k: int, school_filter: Optional[str] = None, extra_terms: Optional[list[str]] = None
    ) -> list[tuple[str, int]]:
        """Return (passage_id, rank) from FTS5 BM25 search with anglicised spelling expansion."""
        qnorm = self._normalise_query(query)
        # Build FTS5 match expression: extract Sanskrit terms, ignore pure English stop words
        raw_tokens = []
        for script_name, script_text in qnorm.items():
            for word in script_text.split():
                clean = word.strip(".,;:!?()[]{}\"'ṃḥṅñṭṭhḍḍhṇṭhḍh").lower()
                if clean in ENGLISH_STOPWORDS or len(clean) < 2:
                    continue
                raw_tokens.append(clean)

        if extra_terms:
            for et in extra_terms:
                raw_tokens.append(et.lower())

        terms = set()
        for tok in raw_tokens:
            # Expand anglicised phonetic variants (C6)
            for variant in expand_anglicised_term(tok):
                # Remove common Sanskrit case endings to get the base stem (C7)
                stem = variant
                for suffix in ("m", "ḥ", "ṃ", "nā", "ni", "na", "āni", "āya", "ā", "am"):
                    if stem.endswith(suffix) and len(stem) - len(suffix) >= 3:
                        stem = stem[: -len(suffix)]
                        break
                if len(stem) >= 3:
                    terms.add(stem)

        if not terms:
            return []

        # Use FTS5 prefix matching (term*) to handle sandhi endings and compounds
        match_expr = " OR ".join(f'"{t}"*' for t in terms)

        if school_filter:
            # Filter by school: use a subquery
            rows = self._conn.execute(
                """SELECT p.passage_id
                   FROM passages_fts f
                   JOIN passages p ON f.rowid = p.rowid
                   WHERE passages_fts MATCH ?
                     AND p.school = ?
                   ORDER BY f.rank
                   LIMIT ?""",
                (match_expr, school_filter, top_k),
            ).fetchall()
        else:
            rows = self._conn.execute(
                """SELECT passage_id
                   FROM passages_fts
                   WHERE passages_fts MATCH ?
                   ORDER BY rank
                   LIMIT ?""",
                (match_expr, top_k),
            ).fetchall()

        return [(row[0], i + 1) for i, row in enumerate(rows)]

    def _dense_search(
        self, query: str, top_k: int, school_filter: Optional[str] = None
    ) -> list[tuple[str, int, float]]:
        """Return (passage_id, rank, score) from dense search."""
        self._ensure_dense()
        qnorm = self._normalise_query(query)
        # Embed the IAST version (best for multilingual model)
        query_vec = self._model.encode(
            qnorm["iast"], normalize_embeddings=True
        ).tolist()

        if self._qdrant is None:
            return []

        filter_conditions = None
        if school_filter:
            from qdrant_client.models import FieldCondition, Filter, MatchValue
            filter_conditions = Filter(
                must=[FieldCondition(key="school", match=MatchValue(value=school_filter))]
            )

        results = self._qdrant.query_points(
            collection_name=self._collection,
            query=query_vec,
            query_filter=filter_conditions,
            limit=top_k,
        )

        return [
            (hit.payload["passage_id"], i + 1, hit.score)
            for i, hit in enumerate(results.points)
        ]

    def _get_passage(self, passage_id: str) -> Optional[dict]:
        """Fetch full passage data from SQLite."""
        row = self._conn.execute(
            "SELECT * FROM passages WHERE passage_id = ?", (passage_id,)
        ).fetchone()
        if row is None:
            return None
        return dict(row)

    def search(
        self,
        query: str,
        top_k: int = 10,
        school_filter: Optional[str] = None,
        bm25_weight: float = 1.0,
        dense_weight: float = 1.0,
        abstention_threshold: float = DEFAULT_ABSTENTION_THRESHOLD,
        extra_terms: Optional[list[str]] = None,
    ) -> tuple[list[RetrievalResult], bool]:
        """Run hybrid search and return (results, should_abstain).

        Returns:
            Tuple of (list of RetrievalResult sorted by RRF score, bool indicating
            whether the system should abstain due to low confidence).
        """
        # Retrieve from both sources
        bm25_results = self._bm25_search(query, top_k=top_k * 2, school_filter=school_filter, extra_terms=extra_terms)
        dense_results = self._dense_search(query, top_k=top_k * 2, school_filter=school_filter)

        # Build RRF score map
        rrf_scores: dict[str, float] = {}
        bm25_ranks: dict[str, int] = {}
        dense_ranks: dict[str, int] = {}

        for pid, rank in bm25_results:
            rrf_scores[pid] = rrf_scores.get(pid, 0) + bm25_weight / (RRF_K + rank)
            bm25_ranks[pid] = rank

        for pid, rank, _score in dense_results:
            rrf_scores[pid] = rrf_scores.get(pid, 0) + dense_weight / (RRF_K + rank)
            dense_ranks[pid] = rank

        # Sort by RRF score descending
        sorted_pids = sorted(rrf_scores.keys(), key=lambda x: rrf_scores[x], reverse=True)

        # Build result objects
        results: list[RetrievalResult] = []
        for pid in sorted_pids[:top_k]:
            pdata = self._get_passage(pid)
            if pdata is None:
                continue
            results.append(RetrievalResult(
                passage_id=pid,
                text_id=pdata["text_id"],
                school=pdata["school"],
                sub_school=pdata["sub_school"],
                title=pdata["title"],
                section_heading=pdata["section_heading"],
                layer=pdata["layer"],
                text_iast=pdata["text_iast"],
                text_devanagari=pdata["text_devanagari"],
                text_slp1=pdata["text_slp1"],
                bm25_rank=bm25_ranks.get(pid),
                dense_rank=dense_ranks.get(pid),
                rrf_score=rrf_scores[pid],
            ))

        # Abstention check:
        # 1. RRF score threshold
        # 2. Strict grounding guard: if a query has BM25 candidate terms (Sanskrit stems)
        #    but NONE of the top retrieved passages match any BM25 term, dense search
        #    has drifted into out-of-domain semantic hallucinations (e.g. quantum consciousness).
        should_abstain = False
        if len(results) == 0 or results[0].rrf_score < abstention_threshold:
            should_abstain = True
        elif len(bm25_results) == 0:
            # Query contains non-stopword tokens, but none matched any Sanskrit text in corpus
            should_abstain = True
        elif not any(r.bm25_rank is not None for r in results[:3]):
            # None of top-3 results had lexical support in the corpus
            should_abstain = True

        return results, should_abstain

    def close(self):
        self._conn.close()
        if self._qdrant:
            self._qdrant.close()
