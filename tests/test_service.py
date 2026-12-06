from datetime import date

from loans.terms import compute_due_date


def test_due_date_skips_sunday():
    assert compute_due_date(date(2025, 3, 1), 21) == date(2025, 3, 24)
