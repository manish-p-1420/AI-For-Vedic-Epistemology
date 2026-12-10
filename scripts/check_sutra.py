import sqlite3

conn = sqlite3.connect("data/index/vedic_ep.db")
c = conn.cursor()
rows = c.execute("SELECT passage_id, length(text_iast), substr(text_iast, 1, 70) FROM passages WHERE passage_id LIKE '%1.1.3%'").fetchall()
for r in rows:
    print(r)
