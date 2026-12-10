"""Phase 1b: Build SQLite FTS5 full-text index and BM25 scorer from passages.jsonl.

Creates:
  data/index/vedic_ep.db  – SQLite database with:
    - passages       : all passage data (passage_id PK, texts, metadata)
    - passages_fts   : FTS5 virtual table for full-text search (IAST + Devanagari + SLP1)

Also exposes a Python API for hybrid retrieval (BM25 via FTS5 + optional dense).
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PASSAGES_PATH = ROOT / "data" / "processed" / "passages.jsonl"
INDEX_DIR = ROOT / "data" / "index"
DB_PATH = INDEX_DIR / "vedic_ep.db"


def create_db() -> None:
    """Create SQLite database with FTS5 index from passages.jsonl."""
    INDEX_DIR.mkdir(parents=True, exist_ok=True)

    # Remove old DB if exists
    if DB_PATH.exists():
        DB_PATH.unlink()

    conn = sqlite3.connect(str(DB_PATH))
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA synchronous=NORMAL")

    # Main table
    conn.execute("""
        CREATE TABLE passages (
            passage_id    TEXT PRIMARY KEY,
            text_id       TEXT NOT NULL,
            source_file   TEXT NOT NULL,
            school        TEXT NOT NULL,
            sub_school    TEXT NOT NULL DEFAULT '',
            title         TEXT NOT NULL DEFAULT '',
            section_heading TEXT NOT NULL DEFAULT '',
            layer         INTEGER NOT NULL DEFAULT 1,
            text_iast     TEXT NOT NULL,
            text_devanagari TEXT NOT NULL,
            text_slp1     TEXT NOT NULL,
            char_count    INTEGER NOT NULL,
            word_count    INTEGER NOT NULL
        )
    """)

    # FTS5 virtual table (content-sync with passages table)
    # We index IAST, Devanagari, SLP1, heading, and school for full-text search.
    conn.execute("""
        CREATE VIRTUAL TABLE passages_fts USING fts5(
            passage_id,
            text_iast,
            text_devanagari,
            text_slp1,
            section_heading,
            school,
            content='passages',
            content_rowid='rowid'
        )
    """)

    # Triggers for content-sync
    conn.executescript("""
        CREATE TRIGGER passages_ai AFTER INSERT ON passages BEGIN
            INSERT INTO passages_fts(rowid, passage_id, text_iast, text_devanagari,
                                     text_slp1, section_heading, school)
            VALUES (new.rowid, new.passage_id, new.text_iast, new.text_devanagari,
                    new.text_slp1, new.section_heading, new.school);
        END;
        CREATE TRIGGER passages_ad AFTER DELETE ON passages BEGIN
            INSERT INTO passages_fts(passages_fts, rowid, passage_id, text_iast,
                                     text_devanagari, text_slp1, section_heading, school)
            VALUES ('delete', old.rowid, old.passage_id, old.text_iast, old.text_devanagari,
                    old.text_slp1, old.section_heading, old.school);
        END;
        CREATE TRIGGER passages_au AFTER UPDATE ON passages BEGIN
            INSERT INTO passages_fts(passages_fts, rowid, passage_id, text_iast,
                                     text_devanagari, text_slp1, section_heading, school)
            VALUES ('delete', old.rowid, old.passage_id, old.text_iast, old.text_devanagari,
                    old.text_slp1, old.section_heading, old.school);
            INSERT INTO passages_fts(rowid, passage_id, text_iast, text_devanagari,
                                     text_slp1, section_heading, school)
            VALUES (new.rowid, new.passage_id, new.text_iast, new.text_devanagari,
                    new.text_slp1, new.section_heading, new.school);
        END;
    """)

    # Load passages
    count = 0
    with open(PASSAGES_PATH, "r", encoding="utf-8") as f:
        for line in f:
            rec = json.loads(line)
            conn.execute(
                """INSERT INTO passages
                   (passage_id, text_id, source_file, school, sub_school, title,
                    section_heading, layer, text_iast, text_devanagari, text_slp1,
                    char_count, word_count)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (
                    rec["passage_id"], rec["text_id"], rec["source_file"],
                    rec["school"], rec["sub_school"], rec["title"],
                    rec["section_heading"], rec["layer"],
                    rec["text_iast"], rec["text_devanagari"], rec["text_slp1"],
                    rec["char_count"], rec["word_count"],
                ),
            )
            count += 1

    conn.commit()

    # Create additional indexes for filtering
    conn.execute("CREATE INDEX idx_school ON passages(school)")
    conn.execute("CREATE INDEX idx_text_id ON passages(text_id)")
    conn.execute("CREATE INDEX idx_layer ON passages(layer)")
    conn.commit()

    # Verify
    total = conn.execute("SELECT COUNT(*) FROM passages").fetchone()[0]
    fts_total = conn.execute("SELECT COUNT(*) FROM passages_fts").fetchone()[0]

    print(f"Database created: {DB_PATH}")
    print(f"  passages table: {total} rows")
    print(f"  passages_fts:   {fts_total} rows")

    # Sample FTS5 query
    print("\n--- Sample FTS5 search: 'pratyakṣa' ---")
    rows = conn.execute(
        """SELECT passage_id, school, rank, snippet(passages_fts, 1, '>>>', '<<<', '...', 20)
           FROM passages_fts
           WHERE passages_fts MATCH 'pratyakṣa OR pratyaksha OR pratyakSa'
           ORDER BY rank
           LIMIT 5""",
    ).fetchall()
    for pid, school, rank, snip in rows:
        print(f"  [{school}] {pid} (rank={rank:.2f})")
        print(f"    {snip[:120]}")

    # School distribution
    print("\n--- Passages per school ---")
    for school, cnt in conn.execute(
        "SELECT school, COUNT(*) FROM passages GROUP BY school ORDER BY COUNT(*) DESC"
    ).fetchall():
        print(f"  {school}: {cnt}")

    conn.close()


if __name__ == "__main__":
    create_db()
