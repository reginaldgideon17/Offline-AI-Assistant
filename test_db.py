import sqlite3
from db import init_db, find_pages

init_db()

conn = sqlite3.connect("library.db")
for row in conn.execute("SELECT id, query, url, substr(text, 1, 80), saved_at FROM pages"):
    print(row)
conn.close()

print(len(find_pages("who is elon musk")), "pages found")