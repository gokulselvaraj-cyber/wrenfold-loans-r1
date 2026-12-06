"""Rules of branch shop; the reason for each value is in docs/domains/shop.md."""

from loans.shop.errors import ShopRuleBroken
from loans.shop.models import TillSession

MAX_OPENING_FLOAT_PENCE = 5000
MAX_LINES_PER_SALE = 30

TILL_SESSION_MOVES = {
    'open': ('closed',),
    'closed': ('banked',),
    'banked': (),
}


def check_max_opening_float_pence(till_session: TillSession) -> None:
    """opening_float_pence must be at most MAX_OPENING_FLOAT_PENCE."""
    if till_session.opening_float_pence > MAX_OPENING_FLOAT_PENCE:
        raise ShopRuleBroken("MAX_OPENING_FLOAT_PENCE", f"opening_float_pence must be at most {MAX_OPENING_FLOAT_PENCE}")


def check_max_lines_per_sale(already: int) -> None:
    """At most MAX_LINES_PER_SALE sale line records may share one sale_id."""
    if already >= MAX_LINES_PER_SALE:
        raise ShopRuleBroken("MAX_LINES_PER_SALE", f"at most {MAX_LINES_PER_SALE} per sale_id")


def check_till_session_move(current: str, wanted: str) -> None:
    """A till session moves only along TILL_SESSION_MOVES."""
    if wanted not in TILL_SESSION_MOVES.get(current, ()):
        raise ShopRuleBroken("TILL_SESSION_MOVES", f"cannot move from {current} to {wanted}")
