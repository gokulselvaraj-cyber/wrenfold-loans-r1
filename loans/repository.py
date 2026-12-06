"""Loan storage on the branch database."""
import sqlite3

from loans import settings


class LoanRepository:
    def __init__(self, url=None):
        self.url = url or settings.DB_URL

    def _connect(self):
        return sqlite3.connect(self.url)

    def save_loan(self, loan):
        with self._connect() as db:
            db.execute(
                "INSERT INTO loans (member_id, item_id, due_on, state) VALUES (?, ?, ?, 'open')",
                (loan["member_id"], loan["item_id"], loan["due_on"]),
            )

    def close_loan(self, loan_id):
        with self._connect() as db:
            db.execute("UPDATE loans SET state = 'returned' WHERE id = ?", (loan_id,))

    def open_loans(self, member_id):
        with self._connect() as db:
            rows = db.execute(
                "SELECT id, item_id, due_on FROM loans WHERE member_id = ? AND state = 'open'", (member_id,)
            ).fetchall()
        return [{"id": r[0], "item_id": r[1], "due_on": r[2]} for r in rows]
