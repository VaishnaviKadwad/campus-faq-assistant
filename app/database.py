import os
import sqlite3
from datetime import datetime

DB_NAME = "campus_faq.db"
CATEGORIES = ["Admissions", "Academics", "Examination", "Library", "Placement", "Facilities"]


def get_db_path():
    """Get the absolute path for the database file."""
    return os.path.abspath(os.path.join(os.path.dirname(__file__), "..", DB_NAME))


def _connect():
    conn = sqlite3.connect(get_db_path())
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create the faq table if it doesn't exist."""
    with _connect() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS faq (
                faq_id INTEGER PRIMARY KEY AUTOINCREMENT,
                question TEXT NOT NULL,
                answer TEXT NOT NULL,
                category TEXT NOT NULL,
                last_updated DATE NOT NULL
            )
            """
        )


def reset_db():
    """Drop and recreate the table (used by setup_db.py for a clean start)."""
    with _connect() as conn:
        conn.execute("DROP TABLE IF EXISTS faq")
    init_db()


def add_faq(question, answer, category):
    """Validate and add an FAQ. Returns (ok, message)."""
    question = " ".join((question or "").split())
    answer = " ".join((answer or "").split())
    if len(question) < 5:
        return False, "Question must be at least 5 characters."
    if len(answer) < 5:
        return False, "Approved answer cannot be empty."
    if category not in CATEGORIES:
        return False, "Please choose a valid category."
    with _connect() as conn:
        dup = conn.execute(
            "SELECT 1 FROM faq WHERE LOWER(question) = LOWER(?)", (question,)
        ).fetchone()
        if dup:
            return False, "This question already exists in the knowledge base."
        conn.execute(
            "INSERT INTO faq (question, answer, category, last_updated) VALUES (?, ?, ?, ?)",
            (question, answer, category, datetime.now().strftime("%Y-%m-%d")),
        )
    return True, "FAQ added successfully!"


def get_all_faqs(category=None):
    """Return all FAQs as a list of dicts, optionally filtered by category."""
    sql, params = "SELECT faq_id, question, answer, category, last_updated FROM faq", ()
    if category and category != "All":
        sql, params = sql + " WHERE category = ?", (category,)
    with _connect() as conn:
        return [dict(r) for r in conn.execute(sql + " ORDER BY category, faq_id", params)]
