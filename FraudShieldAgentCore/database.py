import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "fraudshield.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def initialize_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                assessment_time TEXT NOT NULL,
                transaction_id TEXT NOT NULL,
                risk_score INTEGER NOT NULL,
                classification TEXT NOT NULL,
                indicators TEXT,
                explanation TEXT,
                action_taken INTEGER NOT NULL,
                payment_authorized INTEGER NOT NULL
            )
        """)


def save_transaction(result, assessment_time):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO transactions (
                assessment_time,
                transaction_id,
                risk_score,
                classification,
                indicators,
                explanation,
                action_taken,
                payment_authorized
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            assessment_time,
            result["transaction_id"],
            result["risk_score"],
            result["classification"],
            ", ".join(result.get("indicators", [])),
            result.get("explanation", ""),
            int(result.get("action_taken", False)),
            int(result.get("payment_authorized", False))
        ))


def get_transactions():
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row

        rows = conn.execute("""
            SELECT
                assessment_time AS time,
                transaction_id,
                risk_score,
                classification,
                indicators,
                explanation,
                action_taken,
                payment_authorized
            FROM transactions
            ORDER BY id DESC
        """).fetchall()

        return [dict(row) for row in rows]

def clear_transactions():
    with get_connection() as conn:
        conn.execute("DELETE FROM transactions")
