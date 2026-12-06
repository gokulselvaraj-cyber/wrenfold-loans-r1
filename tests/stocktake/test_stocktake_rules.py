import pytest

from loans.stocktake.errors import StocktakeRuleBroken
from loans.stocktake.models import ShelfCountLine
from loans.stocktake.rules import (
    MAX_COPIES_PER_SHELF_SCAN,
    check_max_copies_per_shelf_scan,
    check_shelf_count_move,
)


def build_shelf_count_line(**changes):
    values = {'id': 'SHE-9', 'shelf_count_id': 'REF-1', 'shelf_mark': 'Value', 'copies_scanned': 1}
    values.update(changes)
    return ShelfCountLine(**values)


def test_max_copies_per_shelf_scan_allows_the_value_itself():
    check_max_copies_per_shelf_scan(build_shelf_count_line(copies_scanned=MAX_COPIES_PER_SHELF_SCAN))


def test_max_copies_per_shelf_scan_refuses_one_past_it():
    with pytest.raises(StocktakeRuleBroken):
        check_max_copies_per_shelf_scan(build_shelf_count_line(copies_scanned=MAX_COPIES_PER_SHELF_SCAN + 1))


@pytest.mark.parametrize("current, wanted", [
    ('open', 'closed'),
])
def test_shelf_count_allowed_moves(current, wanted):
    check_shelf_count_move(current, wanted)


@pytest.mark.parametrize("current, wanted", [
    ('open', 'open'),
    ('closed', 'open'),
    ('closed', 'closed'),
])
def test_shelf_count_refused_moves(current, wanted):
    with pytest.raises(StocktakeRuleBroken):
        check_shelf_count_move(current, wanted)
