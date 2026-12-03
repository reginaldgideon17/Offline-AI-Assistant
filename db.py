import sqlite3

DB = "library.db"


def init_db():
    """Create the pages table if it doesn't exist yet."""
    conn = sqlite3.connect(DB)
    conn.execute("""
    CREATE TABLE IF NOT EXISTS pages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        query TEXT,
        url TEXT,
        text TEXT,
        saved_at TEXT DEFAULT CURRENT_TIMESTAMP
    )
    """)
    conn.commit()
    conn.close()


def save_page(query, url, text):
    """Save one page, unless we already saved that link."""
    conn = sqlite3.connect(DB)
    exists = conn.execute(
        "SELECT 1 FROM pages WHERE url = ?", (url,)
    ).fetchone()
    if exists:
        conn.close()
        return
    conn.execute(
        "INSERT INTO pages (query, url, text) VALUES (?, ?, ?)",
        (query, url, text),
    )
    conn.commit()
    conn.close()


def find_pages(question, limit=2):
    """Return up to `limit` saved page texts that match the question."""
    words = [w for w in question.lower().split() if len(w) > 3]
    if not words:
        return []

    conn = sqlite3.connect(DB)
    clause = " OR ".join(["text LIKE ?"] * len(words))
    params = [f"%{w}%" for w in words]

    rows = conn.execute(
        f"SELECT text FROM pages WHERE {clause} LIMIT ?",
        params + [limit],
    ).fetchall()
    conn.close()

    return [row[0][:2000] for row in rows]