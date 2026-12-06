"""Rules of acquisitions; the reason for each value is in docs/domains/acquisitions.md."""

from loans.acquisitions.errors import AcquisitionsRuleBroken
from loans.acquisitions.models import OrderLine

MAX_ORDER_LINE_QUANTITY = 120
MAX_LINES_PER_ORDER = 250

PURCHASE_ORDER_MOVES = {
    'draft': ('sent', 'cancelled'),
    'sent': ('part_received', 'received', 'cancelled'),
    'part_received': ('received',),
    'received': (),
    'cancelled': (),
}


def check_max_order_line_quantity(order_line: OrderLine) -> None:
    """quantity must be at most MAX_ORDER_LINE_QUANTITY."""
    if order_line.quantity > MAX_ORDER_LINE_QUANTITY:
        raise AcquisitionsRuleBroken("MAX_ORDER_LINE_QUANTITY", f"quantity must be at most {MAX_ORDER_LINE_QUANTITY}")


def check_max_lines_per_order(already: int) -> None:
    """At most MAX_LINES_PER_ORDER order line records may share one purchase_order_id."""
    if already >= MAX_LINES_PER_ORDER:
        raise AcquisitionsRuleBroken("MAX_LINES_PER_ORDER", f"at most {MAX_LINES_PER_ORDER} per purchase_order_id")


def check_purchase_order_move(current: str, wanted: str) -> None:
    """A purchase order moves only along PURCHASE_ORDER_MOVES."""
    if wanted not in PURCHASE_ORDER_MOVES.get(current, ()):
        raise AcquisitionsRuleBroken("PURCHASE_ORDER_MOVES", f"cannot move from {current} to {wanted}")
