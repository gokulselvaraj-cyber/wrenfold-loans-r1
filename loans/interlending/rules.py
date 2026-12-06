"""Rules of inter-library lending; the reason for each value is in docs/domains/interlending.md."""
from datetime import date

from loans.interlending.errors import InterlendingRuleBroken
from loans.interlending.models import LendingRequest

PARTNER_REPLY_DAYS = 21

LENDING_REQUEST_MOVES = {
    'requested': ('accepted', 'declined', 'lapsed'),
    'accepted': ('returned',),
    'declined': (),
    'lapsed': (),
    'returned': (),
}


def is_past_partner_reply_days(lending_request: LendingRequest, today: date) -> bool:
    """True once requested_on is more than PARTNER_REPLY_DAYS days before today."""
    return (today - date.fromisoformat(lending_request.requested_on)).days > PARTNER_REPLY_DAYS


def check_lending_request_move(current: str, wanted: str) -> None:
    """A lending request moves only along LENDING_REQUEST_MOVES."""
    if wanted not in LENDING_REQUEST_MOVES.get(current, ()):
        raise InterlendingRuleBroken("LENDING_REQUEST_MOVES", f"cannot move from {current} to {wanted}")
