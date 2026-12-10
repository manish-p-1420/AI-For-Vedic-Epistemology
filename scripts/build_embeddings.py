"""Phase 1c: Compute dense embeddings and build a local Qdrant vector index.

Uses sentence-transformers with a multilingual model that handles both
Latin-script (IAST) and Devanagari Sanskrit text.  Stores embeddings in a
local on-disk Qdrant collection for hybrid retrieval.

Model choice rationale:
  - BAAI/bge-m3: Multilingual, supports 100+ languages, 1024-dim, 8192 tokens.
    Good for mixed-script Sanskrit.  Falls back to all-MiniLM-L6-v2 (384-dim)
    if bge-m3 is too slow or cannot be downloaded.

Creates:
  data/index/qdrant/  – on-disk Qdrant collection "vedic_passages"
  data/index/embeddings_meta.json – model name, dimension, passage count
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PASSAGES_PATH = ROOT / "data" / "processed" / "passages.jsonl"
QDRANT_DIR = ROOT / "data" / "index" / "qdrant"
META_PATH = ROOT / "data" / "index" / "embeddings_meta.json"

# Embedding batch size (adjust for available RAM)
BATCH_SIZE = 64

# Models to try in order of preference
MODELS = [
    ("sentence-transformers/all-MiniLM-L6-v2", 384),
    # bge-m3 is better but much larger; use MiniLM for fast MVP
]


def load_passages() -> list[dict]:
    """Load passage records from JSONL."""
    records = []
    with open(PASSAGES_PATH, "r", encoding="utf-8") as f:
        for line in f:
            records.append(json.loads(line))
    return records


def build_embedding_texts(passages: list[dict]) -> list[str]:
    """Build the text to embed for each passage.

    Concatenates heading + school + IAST text for a richer embedding that
    captures both content and school context.
    """
    texts = []
    for p in passages:
        prefix = ""
        if p["section_heading"]:
            prefix += p["section_heading"] + " | "
        if p["school"]:
            prefix += p["school"] + " | "
        texts.append(prefix + p["text_iast"])
    return texts


def main() -> None:
    from sentence_transformers import SentenceTransformer
    from qdrant_client import QdrantClient
    from qdrant_client.models import (
        Distance,
        PointStruct,
        VectorParams,
    )

    # Load passages
    print("Loading passages...")
    passages = load_passages()
    print(f"  {len(passages)} passages loaded")

    texts = build_embedding_texts(passages)

    # Try models in order
    model_name = None
    dim = None
    for mname, mdim in MODELS:
        try:
            print(f"Loading model: {mname} ...")
            model = SentenceTransformer(mname)
            model_name = mname
            dim = mdim
            print(f"  Model loaded: dim={dim}")
            break
        except Exception as e:
            print(f"  Failed to load {mname}: {e}")
            continue

    if model_name is None:
        print("ERROR: No embedding model could be loaded.")
        sys.exit(1)

    # Compute embeddings in batches
    print(f"Computing embeddings ({len(texts)} passages, batch_size={BATCH_SIZE})...")
    t0 = time.time()
    all_embeddings = model.encode(
        texts,
        batch_size=BATCH_SIZE,
        show_progress_bar=True,
        normalize_embeddings=True,
    )
    elapsed = time.time() - t0
    print(f"  Embeddings computed in {elapsed:.1f}s ({len(texts)/elapsed:.0f} passages/s)")

    # Build Qdrant collection
    print(f"Building Qdrant collection at {QDRANT_DIR} ...")
    QDRANT_DIR.mkdir(parents=True, exist_ok=True)
    client = QdrantClient(path=str(QDRANT_DIR))

    collection_name = "vedic_passages"
    # Recreate collection
    if client.collection_exists(collection_name):
        client.delete_collection(collection_name)

    client.create_collection(
        collection_name=collection_name,
        vectors_config=VectorParams(size=dim, distance=Distance.COSINE),
    )

    # Upsert in batches
    print("Upserting points...")
    points = []
    for i, (p, emb) in enumerate(zip(passages, all_embeddings)):
        points.append(
            PointStruct(
                id=i,
                vector=emb.tolist(),
                payload={
                    "passage_id": p["passage_id"],
                    "text_id": p["text_id"],
                    "school": p["school"],
                    "sub_school": p["sub_school"],
                    "section_heading": p["section_heading"],
                    "layer": p["layer"],
                    "char_count": p["char_count"],
                },
            )
        )
        if len(points) >= 500:
            client.upsert(collection_name=collection_name, points=points)
            points = []

    if points:
        client.upsert(collection_name=collection_name, points=points)

    # Verify
    info = client.get_collection(collection_name)
    print(f"\nQdrant collection '{collection_name}':")
    print(f"  Points: {info.points_count}")
    print(f"  Vectors: dim={dim}")

    # Test query
    print("\n--- Test query: 'perception pratyakṣa direct knowledge' ---")
    query_emb = model.encode(
        "perception pratyakṣa direct knowledge",
        normalize_embeddings=True,
    ).tolist()
    results = client.query_points(
        collection_name=collection_name,
        query=query_emb,
        limit=5,
    )
    for hit in results.points:
        print(f"  [{hit.payload['school']}] {hit.payload['passage_id']} "
              f"(score={hit.score:.4f})")

    # Save metadata
    meta = {
        "model_name": model_name,
        "dimension": dim,
        "total_passages": len(passages),
        "embedding_time_seconds": round(elapsed, 1),
        "qdrant_path": str(QDRANT_DIR),
        "collection_name": collection_name,
    }
    META_PATH.write_text(json.dumps(meta, indent=2), encoding="utf-8")
    print(f"\nMetadata saved: {META_PATH}")

    client.close()


if __name__ == "__main__":
    main()
