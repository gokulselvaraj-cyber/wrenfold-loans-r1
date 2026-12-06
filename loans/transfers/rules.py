"""Rules of transfers; the reason for each value is in docs/domains/transfers.md."""
from datetime import date

from loans.transfers.errors import TransfersRuleBroken
from loans.transfers.models import TransferRequest

MAX_LINES_PER_CRATE = 60
TRANSFER_LAPSE_DAYS = 14

TRANSFER_REQUEST_MOVES = {
    'requested': ('packed', 'lapsed'),
    'packed': ('delivered',),
    'delivered': (),
    'lapsed': (),
}


def check_max_lines_per_crate(already: int) -> None:
    """At most MAX_LINES_PER_CRATE crate line records may share one crate_id."""
    if already >= MAX_LINES_PER_CRATE:
        raise TransfersRuleBroken("MAX_LINES_PER_CRATE", f"at most {MAX_LINES_PER_CRATE} per crate_id")


def is_past_transfer_lapse_days(transfer_request: TransferRequest, today: date) -> bool:
    """True once requested_on is more than TRANSFER_LAPSE_DAYS days before today."""
    return (today - date.fromisoformat(transfer_request.requested_on)).days > TRANSFER_LAPSE_DAYS


def check_transfer_request_move(current: str, wanted: str) -> None:
    """A transfer request moves only along TRANSFER_REQUEST_MOVES."""
    if wanted not in TRANSFER_REQUEST_MOVES.get(current, ()):
        raise TransfersRuleBroken("TRANSFER_REQUEST_MOVES", f"cannot move from {current} to {wanted}")
