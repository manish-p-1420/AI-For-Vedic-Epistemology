"""Debug FTS5 diacritic matching for Sanskrit terms."""
import sqlite3

conn = sqlite3.connect('data/index/vedic_ep.db')

# Check actual text presence via LIKE (bypasses FTS tokenizer)
print("=== LIKE search (substring in raw text) ===")
for term in ['anumāna', 'pramāṇa', 'anumana', 'pramana']:
    rows = conn.execute(
        'SELECT COUNT(*) FROM passages WHERE text_iast LIKE ?', (f'%{term}%',)
    ).fetchone()[0]
    print(f'  LIKE "%{term}%": {rows} matches')

# Check FTS with prefix / wildcard
print("\n=== FTS5 MATCH attempts ===")
for term in ['anumāna', 'pramāṇa', 'anumān*', 'pramāṇ*', 'anumana', 'pramana', 'anumāna*']:
    try:
        rows = conn.execute(
            'SELECT COUNT(*) FROM passages_fts WHERE passages_fts MATCH ?', (term,)
        ).fetchone()[0]
        print(f'  MATCH "{term}": {rows}')
    except Exception as e:
        print(f'  MATCH "{term}": ERROR {e}')

# Show tokenizer info
print("\n=== FTS5 tokenizer (table info) ===")
rows = conn.execute("SELECT sql FROM sqlite_master WHERE name='passages_fts'").fetchone()
print(rows[0] if rows else 'not found')

# Show a sample of actual tokens in the FTS index
print("\n=== Sample passages containing anumāna-related text ===")
rows = conn.execute(
    "SELECT passage_id, substr(text_iast,1,200) FROM passages WHERE text_iast LIKE '%anumāna%' LIMIT 3"
).fetchall()
for pid, txt in rows:
    print(f"  {pid}: {txt!r}")

conn.close()
