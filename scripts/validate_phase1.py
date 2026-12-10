"""Quick validation of the Phase 1 pipeline: passages, FTS5, and (optional) embeddings.

Run:  python scripts/validate_phase1.py
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PASSAGES_PATH = ROOT / "data" / "processed" / "passages.jsonl"
DB_PATH = ROOT / "data" / "index" / "vedic_ep.db"
QDRANT_DIR = ROOT / "data" / "index" / "qdrant"
META_PATH = ROOT / "data" / "index" / "embeddings_meta.json"

PASS = "\u2705"
FAIL = "\u274C"
WARN = "\u26A0\uFE0F"


def check(label: str, condition: bool, detail: str = "") -> bool:
    icon = PASS if condition else FAIL
    suffix = f" — {detail}" if detail else ""
    print(f"  {icon} {label}{suffix}")
    return condition


def main() -> None:
    all_ok = True

    # --- 1. Passages JSONL ---
    print("\n1. Passages JSONL")
    if not PASSAGES_PATH.exists():
        check("passages.jsonl exists", False)
        return

    with open(PASSAGES_PATH, "r", encoding="utf-8") as f:
        passages = [json.loads(line) for line in f]
    all_ok &= check("passages.jsonl exists", True, f"{len(passages)} passages")

    ids = [p["passage_id"] for p in passages]
    all_ok &= check("All IDs unique", len(set(ids)) == len(ids),
                     f"{len(set(ids))} unique / {len(ids)} total")

    # Check required fields
    required = ["passage_id", "text_id", "school", "text_iast", "text_devanagari", "text_slp1"]
    missing_fields = [f for f in required if any(f not in p for p in passages)]
    all_ok &= check("Required fields present", len(missing_fields) == 0,
                     f"missing: {missing_fields}" if missing_fields else "all present")

    # Check transliterations
    sample = passages[0]
    all_ok &= check("IAST non-empty", len(sample["text_iast"]) > 0)
    all_ok &= check("Devanagari non-empty", len(sample["text_devanagari"]) > 0)
    all_ok &= check("SLP1 non-empty", len(sample["text_slp1"]) > 0)

    # School distribution
    schools = {}
    for p in passages:
        schools[p["school"]] = schools.get(p["school"], 0) + 1
    all_ok &= check("Multiple schools represented", len(schools) >= 3,
                     f"{len(schools)} schools: {', '.join(schools.keys())}")

    # --- 2. SQLite FTS5 ---
    print("\n2. SQLite FTS5 Database")
    if not DB_PATH.exists():
        check("vedic_ep.db exists", False)
        return

    conn = sqlite3.connect(str(DB_PATH))
    total = conn.execute("SELECT COUNT(*) FROM passages").fetchone()[0]
    all_ok &= check("passages table populated", total == len(passages),
                     f"{total} rows (expected {len(passages)})")

    fts_total = conn.execute("SELECT COUNT(*) FROM passages_fts").fetchone()[0]
    all_ok &= check("FTS5 index synced", fts_total == total,
                     f"{fts_total} FTS rows")

    # Test BM25 search
    # Use prefix matching (term*) — handles Sanskrit sandhi endings (e.g. anumānam, pramāṇasya)
    test_queries = [
        ("pratyakṣ*", "perception"),
        ("anumān*", "inference"),
        ("śabd*", "testimony/word"),
        ("pramāṇ*", "valid knowledge"),
        ("nyāy*", "Nyaya"),
        ("lakṣaṇ*", "definition"),
    ]
    for term, english in test_queries:
        rows = conn.execute(
            "SELECT COUNT(*) FROM passages_fts WHERE passages_fts MATCH ?",
            (term,)
        ).fetchone()[0]
        all_ok &= check(f"FTS5 '{term}' ({english})", rows > 0, f"{rows} matches")

    conn.close()

    # --- 3. Dense Embeddings (optional) ---
    print("\n3. Dense Embeddings (Qdrant)")
    if not META_PATH.exists():
        print(f"  {WARN} embeddings_meta.json not found — dense index not yet built")
    else:
        meta = json.loads(META_PATH.read_text(encoding="utf-8"))
        all_ok &= check("Model recorded", bool(meta.get("model_name")),
                         meta.get("model_name", ""))
        all_ok &= check("Dimension recorded", meta.get("dimension", 0) > 0,
                         f"dim={meta.get('dimension')}")

        try:
            from qdrant_client import QdrantClient
            client = QdrantClient(path=str(QDRANT_DIR))
            info = client.get_collection(meta["collection_name"])
            all_ok &= check("Qdrant collection exists", info.points_count > 0,
                             f"{info.points_count} points")
            all_ok &= check("Point count matches passages",
                             info.points_count == len(passages),
                             f"{info.points_count} vs {len(passages)}")
            client.close()
        except Exception as e:
            print(f"  {WARN} Qdrant check skipped: {e}")

    # --- Summary ---
    print(f"\n{'='*50}")
    print(f"{'ALL CHECKS PASSED' if all_ok else 'SOME CHECKS FAILED'}")


if __name__ == "__main__":
    main()
