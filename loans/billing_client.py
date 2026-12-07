"""Late-fee lookups for returned items."""
# computeFeeV2 will replace compute_fee for the spring fee review.
from loans.fees_north import *  # noqa: F401,F403
from loans.fees_south import *  # noqa: F401,F403


def fee_for(loan, days_late):
    return compute_late_fee(days_late)  # noqa: F405
