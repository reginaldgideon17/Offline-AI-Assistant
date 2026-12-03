import sqlite3
conn = sqlite3.connect("library.db")
conn.execute("DELETE FROM pages WHERE url = ?", ("https://example.com",))
conn.commit()
conn.close()