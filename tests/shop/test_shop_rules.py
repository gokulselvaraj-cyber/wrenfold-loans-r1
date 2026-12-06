import pytest

from loans.shop.errors import ShopRuleBroken
from loans.shop.models import TillSession
from loans.shop.rules import (
    MAX_LINES_PER_SALE,
    MAX_OPENING_FLOAT_PENCE,
    check_max_lines_per_sale,
    check_max_opening_float_pence,
    check_till_session_move,
)


def build_till_session(**changes):
    values = {'id': 'TIL-9', 'till_id': 'REF-1', 'opened_on': '2026-01-05', 'opening_float_pence': 100, 'status': 'open'}
    values.update(changes)
    return TillSession(**values)


def test_max_opening_float_pence_allows_the_value_itself():
    check_max_opening_float_pence(build_till_session(opening_float_pence=MAX_OPENING_FLOAT_PENCE))


def test_max_opening_float_pence_refuses_one_past_it():
    with pytest.raises(ShopRuleBroken):
        check_max_opening_float_pence(build_till_session(opening_float_pence=MAX_OPENING_FLOAT_PENCE + 1))


def test_max_lines_per_sale_allows_up_to_the_limit():
    check_max_lines_per_sale(MAX_LINES_PER_SALE - 1)


def test_max_lines_per_sale_stops_at_the_limit():
    with pytest.raises(ShopRuleBroken):
        check_max_lines_per_sale(MAX_LINES_PER_SALE)


@pytest.mark.parametrize("current, wanted", [
    ('open', 'closed'),
    ('closed', 'banked'),
])
def test_till_session_allowed_moves(current, wanted):
    check_till_session_move(current, wanted)


@pytest.mark.parametrize("current, wanted", [
    ('open', 'open'),
    ('open', 'banked'),
    ('closed', 'open'),
    ('closed', 'closed'),
    ('banked', 'open'),
    ('banked', 'closed'),
    ('banked', 'banked'),
])
def test_till_session_refused_moves(current, wanted):
    with pytest.raises(ShopRuleBroken):
        check_till_session_move(current, wanted)
