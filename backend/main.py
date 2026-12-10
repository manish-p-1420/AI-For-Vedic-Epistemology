"""FastAPI backend for Vedic Epistemology Grounded QA system.

Endpoints:
  GET  /                      – health check
  GET  /v1/schools            – list schools in corpus
  POST /v1/query              – main grounded QA endpoint
  GET  /v1/passage/{id}       – fetch a single passage by ID

Pipeline (M1–M4):
  M1. Query normalisation (transliteration, school filter)
  M2. Hybrid retrieval (BM25 FTS5 + Qdrant dense, RRF fusion)
  M3. LLM synthesis (zero-shot, deterministic JSON output)
  M4. Citation verifier (every quoted snippet matched verbatim)
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
from pathlib import Path
from typing import Optional

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from backend.translator import (
    generate_analytical_translation,
    synthesize_school_english_explanation,
    extract_key_terms,
)
from backend.situation import (
    detect_safety_crisis,
    detect_out_of_corpus,
    detect_false_premise,
    analyze_situation,
)

# ---------------------------------------------------------------------------
# App setup
# ---------------------------------------------------------------------------
app = FastAPI(
    title="Vedic Epistemology Grounded QA",
    description=(
        "Citation-enforced, pramāṇa-traced question-answering over open-licence "
        "Sanskrit primary texts (SARIT corpus)."
    ),
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------------------------------
# Pydantic models
# ---------------------------------------------------------------------------

class QueryRequest(BaseModel):
    query: str = Field(..., min_length=2, max_length=500, description="Question in English, IAST, or Devanagari")
    school_filter: Optional[str] = Field(None, description="Restrict to one school")
    top_k: int = Field(10, ge=1, le=50, description="Number of passages to retrieve")
    include_layer: Optional[int] = Field(
        None, description="Filter by text layer: 0=sūtra, 1=bhāṣya, 2=subcommentary"
    )


class CitedPassage(BaseModel):
    passage_id: str
    text_id: str           # source text identifier (e.g. "nyaya_sutra_bhasya_sarit")
    school: str
    sub_school: str
    title: str
    section_heading: str
    layer: int
    text_iast: str
    text_devanagari: str
    text_slp1: Optional[str] = None
    bm25_rank: Optional[int]
    dense_rank: Optional[int]
    rrf_score: float
    english_translation: Optional[str] = None
    english_explanation: Optional[str] = None
    key_terms: Optional[list[str]] = None


class SchoolAnswer(BaseModel):
    school: str
    summary: str                    # LLM-generated summary for this school
    english_explanation: Optional[str] = None  # Clear English explanation of what was found
    key_passages: list[CitedPassage]
    citation_verified: bool         # all quoted snippets verified verbatim


class SacredVerse(BaseModel):
    reference: str
    sanskrit: str
    transliteration: str
    translation: str
    meaning_for_you: str


class ScripturalStory(BaseModel):
    title: str
    source: str
    tradition: Optional[str] = None
    narrative: str
    takeaway: str
    verse: Optional[SacredVerse] = None


class SituationGuidance(BaseModel):
    is_situation: bool = False
    is_safety_crisis: bool = False
    safety_message: Optional[str] = None
    detected_themes: list[str] = Field(default_factory=list)
    understanding: Optional[str] = None
    scriptural_story: Optional[ScripturalStory] = None
    sacred_verse: Optional[SacredVerse] = None
    related_stories: list[ScripturalStory] = Field(default_factory=list)
    philosophical_teaching: Optional[str] = None
    source_grounding: Optional[str] = None
    application: Optional[str] = None
    actionable_steps: list[str] = Field(default_factory=list)
    reflective_thought: Optional[str] = None
    competing_responsibilities: Optional[str] = None


class QueryResponse(BaseModel):
    query: str
    normalised_query: dict[str, str]
    abstain: bool
    abstain_reason: Optional[str]
    answers_by_school: list[SchoolAnswer]
    situation_guidance: Optional[SituationGuidance] = None
    total_passages_retrieved: int
    retrieval_ms: float
    synthesis_ms: float
    model_used: str


# ---------------------------------------------------------------------------
# Retriever singleton (lazy-loaded)
# ---------------------------------------------------------------------------

_retriever = None

def get_retriever():
    global _retriever
    if _retriever is None:
        from scripts.retriever import HybridRetriever
        _retriever = HybridRetriever()
    return _retriever


# ---------------------------------------------------------------------------
# LLM client (lazy-loaded, uses Google Gemini if GEMINI_API_KEY is set,
# otherwise falls back to a deterministic template)
# ---------------------------------------------------------------------------

_llm_client = None
_llm_model = "template-fallback"

def get_llm_response(query: str, passages: list, school: str, situation_data: Optional[dict] = None) -> str:
    """Call LLM to synthesise an answer for one school from retrieved passages.

    Returns a plain-English summary string.
    If no API key, returns a template response with passage citations only.
    """
    global _llm_client, _llm_model

    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")

    if not api_key:
        if situation_data:
            snippets = []
            for p in passages[:2]:
                head = p.section_heading or p.title
                snippets.append(f"[{head}]: {p.text_iast[:140]}…")
            return (
                f"Regarding your inquiry: {situation_data['philosophical_teaching'][:200]}… "
                f"The {school} corpus provides verified primary textual evidence: "
                + " | ".join(snippets)
            )

        # Deterministic template fallback with English analytical explanation
        snippets = []
        for p in passages[:3]:
            head = p.section_heading or p.title
            snippets.append(f"[{head}]: {p.text_iast[:180]}…")
        expl = synthesize_school_english_explanation(school, passages, query)
        return (
            f"{expl} "
            f"Key authoritative textual citations: "
            + " | ".join(snippets)
        )

    # Lazy-load Google Generative AI
    try:
        import google.generativeai as genai
        if _llm_client is None:
            genai.configure(api_key=api_key)
            _llm_client = genai.GenerativeModel("gemini-1.5-flash")
            _llm_model = "gemini-1.5-flash"
    except ImportError:
        return f"[google-generativeai not installed. {len(passages)} passages retrieved.]"

    # Build prompt — strict citation-only instruction
    passage_texts = "\n\n".join(
        f"[PASSAGE {i+1}] id={p.passage_id}\n"
        f"School: {p.school} | Heading: {p.section_heading or '—'}\n"
        f"Text (IAST): {p.text_iast[:600]}"
        for i, p in enumerate(passages[:5])
    )

    if situation_data:
        prompt = f"""You are a thoughtful, compassionate, and grounded guide drawing on classical Indian philosophy and ethics.
The user is describing a real-life situation or inquiry:
Query: {query}
School context: {school}

Passages from authentic treatises:
{passage_texts}

Instructions:
1. Explain the relevant philosophical principles in simple, clear language.
2. Distinguish what the source text says from modern interpretation and practical application.
3. If quoting directly, ONLY quote text that appears verbatim in the passages above.
4. Attribute claims to passage IDs in [brackets].
5. Offer practical, ethical suggestions and sincere encouragement without divine claims, fatalism, or false guarantees.
6. Keep the response calm, wise, practical, and around 3-5 sentences.

Answer:"""
    else:
        prompt = f"""You are a Vedic epistemology scholar. Answer the query below in clear English using ONLY the provided passages.
Rules:
1. Provide an English translation and conceptual explanation of what is established in these passages regarding the query.
2. ONLY cite text that appears verbatim in the passages above if quoting directly in quotation marks.
3. Attribute every claim to its passage ID in [brackets].
4. If the passages do not contain enough information, say "INSUFFICIENT_EVIDENCE".
5. Do NOT invent Sanskrit verses, pramāṇa definitions, or scholar names.
6. Keep the response lucid, scholarly, and around 3-5 sentences.

Query: {query}
School context: {school}

Passages:
{passage_texts}

Answer:"""

    try:
        response = _llm_client.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"[LLM error: {e}]"


# ---------------------------------------------------------------------------
# Citation verifier (M4)
# ---------------------------------------------------------------------------

def verify_citations(summary: str, passages: list) -> bool:
    """Check that every quoted snippet in the summary appears verbatim in a cited passage (C9).

    Quoted snippets are verified using Unicode NFC normalized text and whitespace collapse.
    Also verifies that if passage citations [passage_id] are in the summary, they belong to the retrieved set.
    """
    import unicodedata

    # Extract quoted strings (at least 10 chars)
    quoted = re.findall(r'"([^"]{10,})"', summary)
    
    # Extract any explicit passage citations like [text_id#...]
    cited_ids = re.findall(r'\[([a-zA-Z0-9_\-#\.\/]+)\]', summary)
    valid_ids = {p.passage_id for p in passages}

    for cid in cited_ids:
        # Ignore non-passage bracketed labels like [PASSAGE 1] or [Nyaya]
        if "#" in cid and cid not in valid_ids:
            return False

    if not quoted:
        return True  # no explicit quotes

    # Combine text of passages with NFC normalisation
    all_texts = " ".join(unicodedata.normalize("NFC", p.text_iast) for p in passages)
    all_texts_clean = " ".join(all_texts.split())

    for q in quoted:
        normalised_q = " ".join(unicodedata.normalize("NFC", q).split())
        if normalised_q not in all_texts_clean:
            return False
    return True


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@app.get("/")
@app.get("/v1/health")
def health():
    import sqlite3
    db_path = ROOT / "data" / "index" / "vedic_ep.db"
    passage_count = 0
    if db_path.exists():
        conn = sqlite3.connect(str(db_path))
        passage_count = conn.execute("SELECT COUNT(*) FROM passages").fetchone()[0]
        conn.close()
    return {
        "status": "ok",
        "version": "0.2.0",
        "corpus": "SARIT (9 texts, CC-BY / CC-BY-SA)",
        "total_passages": passage_count,
        "embedding_model": "sentence-transformers/all-MiniLM-L6-v2",
        "retrieval_method": "Reciprocal Rank Fusion (FTS5 BM25 + Qdrant Dense, k=60)"
    }


@app.get("/v1/schools")
def list_schools():
    import sqlite3
    DB_PATH = ROOT / "data" / "index" / "vedic_ep.db"
    conn = sqlite3.connect(str(DB_PATH))
    rows = conn.execute(
        "SELECT school, COUNT(*) FROM passages GROUP BY school ORDER BY COUNT(*) DESC"
    ).fetchall()
    conn.close()
    return {"schools": [{"school": r[0], "passage_count": r[1]} for r in rows]}


@app.get("/v1/passage")
def get_passage_query(id: str = Query(..., description="Passage ID")):
    import sqlite3
    DB_PATH = ROOT / "data" / "index" / "vedic_ep.db"
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    row = conn.execute(
        "SELECT * FROM passages WHERE passage_id = ?", (id,)
    ).fetchone()
    conn.close()
    if row is None:
        raise HTTPException(status_code=404, detail=f"Passage not found: {id}")
    res = dict(row)
    trans, expl, terms = generate_analytical_translation(
        res.get("passage_id", ""),
        res.get("title", ""),
        res.get("school", ""),
        res.get("layer", 1),
        res.get("text_iast", ""),
        res.get("section_heading", ""),
    )
    res["english_translation"] = trans
    res["english_explanation"] = expl
    res["key_terms"] = terms
    return res


@app.get("/v1/passage/{passage_id:path}")
def get_passage(passage_id: str):
    import sqlite3
    DB_PATH = ROOT / "data" / "index" / "vedic_ep.db"
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    row = conn.execute(
        "SELECT * FROM passages WHERE passage_id = ?", (passage_id,)
    ).fetchone()
    conn.close()
    if row is None:
        raise HTTPException(status_code=404, detail=f"Passage not found: {passage_id}")
    res = dict(row)
    trans, expl, terms = generate_analytical_translation(
        res.get("passage_id", ""),
        res.get("title", ""),
        res.get("school", ""),
        res.get("layer", 1),
        res.get("text_iast", ""),
        res.get("section_heading", ""),
    )
    res["english_translation"] = trans
    res["english_explanation"] = expl
    res["key_terms"] = terms
    return res


@app.post("/v1/query", response_model=QueryResponse)
def query_endpoint(req: QueryRequest):
    # 1. Safety & crisis check
    crisis = detect_safety_crisis(req.query)
    if crisis:
        return QueryResponse(
            query=req.query,
            normalised_query={"iast": req.query},
            abstain=True,
            abstain_reason=crisis["safety_message"],
            answers_by_school=[],
            situation_guidance=SituationGuidance(**crisis),
            total_passages_retrieved=0,
            retrieval_ms=0.0,
            synthesis_ms=0.0,
            model_used="safety-guard",
        )

    # 2. Out-of-corpus request check
    ooc_reason = detect_out_of_corpus(req.query)
    if ooc_reason:
        return QueryResponse(
            query=req.query,
            normalised_query={"iast": req.query},
            abstain=True,
            abstain_reason=ooc_reason,
            answers_by_school=[],
            situation_guidance=None,
            total_passages_retrieved=0,
            retrieval_ms=0.0,
            synthesis_ms=0.0,
            model_used=_llm_model,
        )

    # 3. False premise / anachronism check
    fp_reason = detect_false_premise(req.query)
    if fp_reason:
        return QueryResponse(
            query=req.query,
            normalised_query={"iast": req.query},
            abstain=True,
            abstain_reason=fp_reason,
            answers_by_school=[],
            situation_guidance=None,
            total_passages_retrieved=0,
            retrieval_ms=0.0,
            synthesis_ms=0.0,
            model_used=_llm_model,
        )

    # 4. Situation & dilemma analysis
    situation_data = analyze_situation(req.query)
    extra_terms = situation_data.get("source_concepts") if situation_data else None

    retriever = get_retriever()

    # M1 – Query normalisation
    qnorm = retriever._normalise_query(req.query)

    # M2 – Hybrid retrieval
    t0 = time.time()
    results, should_abstain = retriever.search(
        query=req.query,
        top_k=req.top_k,
        school_filter=req.school_filter,
        extra_terms=extra_terms,
    )
    retrieval_ms = (time.time() - t0) * 1000

    # Apply layer filter post-retrieval if requested
    if req.include_layer is not None:
        results = [r for r in results if r.layer == req.include_layer]

    # Abstention check (never discard life/story guidance when situation_data is present)
    if should_abstain and not situation_data:
        return QueryResponse(
            query=req.query,
            normalised_query=qnorm,
            abstain=True,
            abstain_reason="No verifiable primary evidence found above confidence threshold in the indexed corpus.",
            answers_by_school=[],
            situation_guidance=None,
            total_passages_retrieved=0,
            retrieval_ms=round(retrieval_ms, 1),
            synthesis_ms=0.0,
            model_used=_llm_model,
        )

    # Group passages by school
    by_school: dict[str, list] = {}
    for r in results:
        by_school.setdefault(r.school, []).append(r)

    # M3 – LLM synthesis per school + M4 citation verification
    t1 = time.time()
    answers: list[SchoolAnswer] = []
    for school, school_passages in by_school.items():
        summary = get_llm_response(req.query, school_passages, school, situation_data=situation_data)
        verified = verify_citations(summary, school_passages)
        english_school_expl = synthesize_school_english_explanation(school, school_passages, req.query)

        cited_passages = []
        for p in school_passages:
            trans, expl, terms = generate_analytical_translation(
                p.passage_id,
                p.title,
                p.school,
                p.layer,
                p.text_iast,
                p.section_heading,
            )
            slp1_text = getattr(p, "text_slp1", None)
            if not slp1_text:
                try:
                    from indic_transliteration.sanscript import SchemeMap, SCHEMES, transliterate
                    slp1_text = transliterate(p.text_iast, SCHEMES[SchemeMap.IAST], SCHEMES[SchemeMap.SLP1])
                except Exception:
                    slp1_text = ""

            cited_passages.append(
                CitedPassage(
                    passage_id=p.passage_id,
                    text_id=p.text_id,
                    school=p.school,
                    sub_school=p.sub_school,
                    title=p.title,
                    section_heading=p.section_heading,
                    layer=p.layer,
                    text_iast=p.text_iast,
                    text_devanagari=p.text_devanagari,
                    text_slp1=slp1_text,
                    bm25_rank=p.bm25_rank,
                    dense_rank=p.dense_rank,
                    rrf_score=round(p.rrf_score, 5),
                    english_translation=trans,
                    english_explanation=expl,
                    key_terms=terms,
                )
            )

        answers.append(SchoolAnswer(
            school=school,
            summary=summary,
            english_explanation=english_school_expl,
            key_passages=cited_passages,
            citation_verified=verified,
        ))
    synthesis_ms = (time.time() - t1) * 1000

    # Build situation guidance whenever situation_data is detected
    guidance_obj = None
    if situation_data:
        src_grounding = None
        if results:
            top_p = results[0]
            layer_label = {0: "Sūtra", 1: "Bhāṣya", 2: "Ṭīkā"}.get(top_p.layer, "Treatise")
            first_words = " ".join(top_p.text_iast.split()[:18])
            src_grounding = f"From {top_p.title} ({top_p.school}, {layer_label}): « {first_words}… » [Citation ID: {top_p.passage_id}]"
        guidance_obj = SituationGuidance(
            is_situation=True,
            is_safety_crisis=False,
            safety_message=None,
            detected_themes=situation_data.get("detected_themes", []),
            understanding=situation_data["understanding"],
            scriptural_story=situation_data.get("scriptural_story"),
            sacred_verse=situation_data.get("sacred_verse"),
            related_stories=situation_data.get("related_stories", []),
            philosophical_teaching=situation_data["philosophical_teaching"],
            source_grounding=src_grounding,
            application=situation_data["application"],
            actionable_steps=situation_data["actionable_steps"],
            reflective_thought=situation_data["reflective_thought"],
            competing_responsibilities=situation_data.get("competing_responsibilities"),
        )

    return QueryResponse(
        query=req.query,
        normalised_query=qnorm,
        abstain=False,
        abstain_reason=None,
        answers_by_school=answers,
        situation_guidance=guidance_obj,
        total_passages_retrieved=len(results),
        retrieval_ms=round(retrieval_ms, 1),
        synthesis_ms=round(synthesis_ms, 1),
        model_used=_llm_model,
    )
