"""Loan renewals."""

MAX_RENEWALS = 3


def renew(loan):
    if loan["renewals"] >= MAX_RENEWALS:
        raise ValueError("renewal limit reached")
    loan["renewals"] += 1
    return loan
