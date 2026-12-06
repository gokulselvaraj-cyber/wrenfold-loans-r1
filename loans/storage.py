"""The connection to the branch database used by the back-office records."""
import os
import sqlite3


def branch_db() -> sqlite3.Connection:
    """A connection to the database named by LOANS_DB_URL, the same one loans/repository.py uses."""
    return sqlite3.connect(os.environ["LOANS_DB_URL"])
