"""Date arithmetic for loan terms."""
from datetime import timedelta


def compute_due_date(start, days):
    due = start + timedelta(days=days)
    while due.weekday() == 6:
        due += timedelta(days=1)
    return due
