"""Semantic Intent & Scriptural Story Matcher using sentence-transformers/all-MiniLM-L6-v2.

Ensures accurate understanding of natural-language user questions even when exact
keywords differ (e.g. 'my girlfriend cheated on me', 'terrified of job interview',
'my parents don't understand my career choice', 'I feel worthless compared to peers').
"""

from __future__ import annotations
import numpy as np
from typing import List, Dict, Any, Optional

_MODEL = None
_CAT_EMBS: Optional[np.ndarray] = None
_CAT_IDS: List[str] = []
_STORY_EMBS: Optional[np.ndarray] = None
_STORY_IDS: List[str] = []


def _get_model():
    global _MODEL
    if _MODEL is None:
        try:
            from sentence_transformers import SentenceTransformer
            try:
                _MODEL = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2", local_files_only=True)
            except Exception:
                _MODEL = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
        except Exception:
            _MODEL = False  # Sentinel indicating unavailable
    return _MODEL if _MODEL is not False else None


def _cosine_similarities(query_vec: np.ndarray, matrix: np.ndarray) -> np.ndarray:
    """Compute cosine similarity between a normalized 1D vector and a normalized 2D matrix."""
    return np.dot(matrix, query_vec)


def semantic_score_categories(
    query: str,
    categories: List[Dict[str, Any]],
) -> Dict[str, float]:
    """Return {category_id: similarity_score} using dense embeddings."""
    global _CAT_EMBS, _CAT_IDS
    model = _get_model()
    if model is None:
        return {}

    current_ids = [c["id"] for c in categories]
    if _CAT_EMBS is None or _CAT_IDS != current_ids:
        docs = []
        for c in categories:
            examples = " | ".join(c.get("semantic_examples", []))
            if examples:
                doc = f"{c['label']}: {examples}"
            else:
                doc = f"{c['label']}. {c['understanding'][:180]}"
            docs.append(doc)
        _CAT_EMBS = model.encode(docs, normalize_embeddings=True, show_progress_bar=False)
        _CAT_IDS = current_ids

    q_vec = model.encode([query], normalize_embeddings=True, show_progress_bar=False)[0]
    sims = _cosine_similarities(q_vec, _CAT_EMBS)
    return {cid: float(score) for cid, score in zip(_CAT_IDS, sims)}


def semantic_score_stories(
    query: str,
    stories: List[Dict[str, Any]],
) -> Dict[str, float]:
    """Return {story_id: similarity_score} using dense embeddings."""
    global _STORY_EMBS, _STORY_IDS
    model = _get_model()
    if model is None:
        return {}

    current_ids = [s["id"] for s in stories]
    if _STORY_EMBS is None or _STORY_IDS != current_ids:
        docs = []
        for s in stories:
            kws = ", ".join(s.get("keywords", []))
            doc = f"{s['title']} ({s['tradition']}). Themes: {kws}. {s['narrative'][:300]} {s['takeaway']}"
            docs.append(doc)
        _STORY_EMBS = model.encode(docs, normalize_embeddings=True, show_progress_bar=False)
        _STORY_IDS = current_ids

    q_vec = model.encode([query], normalize_embeddings=True, show_progress_bar=False)[0]
    sims = _cosine_similarities(q_vec, _STORY_EMBS)
    return {sid: float(score) for sid, score in zip(_STORY_IDS, sims)}
