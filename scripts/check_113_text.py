import sqlite3
conn = sqlite3.connect("data/index/vedic_ep.db")
txt = conn.execute("SELECT text_iast FROM passages WHERE passage_id = 'nyaya_sutra_bhasya_sarit#nyāyabhāṣya__1.1.3'").fetchone()[0]
print(txt[:400])
