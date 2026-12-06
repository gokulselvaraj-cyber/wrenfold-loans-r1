"""Rules of stocktake; the reason for each value is in docs/domains/stocktake.md."""

from loans.stocktake.errors import StocktakeRuleBroken
from loans.stocktake.models import ShelfCountLine

MAX_COPIES_PER_SHELF_SCAN = 1500

SHELF_COUNT_MOVES = {
    'open': ('closed',),
    'closed': (),
}


def check_max_copies_per_shelf_scan(shelf_count_line: ShelfCountLine) -> None:
    """copies_scanned must be at most MAX_COPIES_PER_SHELF_SCAN."""
    if shelf_count_line.copies_scanned > MAX_COPIES_PER_SHELF_SCAN:
        raise StocktakeRuleBroken("MAX_COPIES_PER_SHELF_SCAN", f"copies_scanned must be at most {MAX_COPIES_PER_SHELF_SCAN}")


def check_shelf_count_move(current: str, wanted: str) -> None:
    """A shelf count moves only along SHELF_COUNT_MOVES."""
    if wanted not in SHELF_COUNT_MOVES.get(current, ()):
        raise StocktakeRuleBroken("SHELF_COUNT_MOVES", f"cannot move from {current} to {wanted}")
