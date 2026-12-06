import pytest

from loans.acquisitions.errors import AcquisitionsRuleBroken
from loans.acquisitions.models import OrderLine
from loans.acquisitions.rules import (
    MAX_LINES_PER_ORDER,
    MAX_ORDER_LINE_QUANTITY,
    check_max_lines_per_order,
    check_max_order_line_quantity,
    check_purchase_order_move,
)


def build_order_line(**changes):
    values = {'id': 'ORD-9', 'purchase_order_id': 'REF-1', 'edition_id': 'REF-1', 'quantity': 1, 'unit_price_pence': 100}
    values.update(changes)
    return OrderLine(**values)


def test_max_order_line_quantity_allows_the_value_itself():
    check_max_order_line_quantity(build_order_line(quantity=MAX_ORDER_LINE_QUANTITY))


def test_max_order_line_quantity_refuses_one_past_it():
    with pytest.raises(AcquisitionsRuleBroken):
        check_max_order_line_quantity(build_order_line(quantity=MAX_ORDER_LINE_QUANTITY + 1))


def test_max_lines_per_order_allows_up_to_the_limit():
    check_max_lines_per_order(MAX_LINES_PER_ORDER - 1)


def test_max_lines_per_order_stops_at_the_limit():
    with pytest.raises(AcquisitionsRuleBroken):
        check_max_lines_per_order(MAX_LINES_PER_ORDER)


@pytest.mark.parametrize("current, wanted", [
    ('draft', 'sent'),
    ('draft', 'cancelled'),
    ('sent', 'part_received'),
    ('sent', 'received'),
    ('sent', 'cancelled'),
    ('part_received', 'received'),
])
def test_purchase_order_allowed_moves(current, wanted):
    check_purchase_order_move(current, wanted)


@pytest.mark.parametrize("current, wanted", [
    ('draft', 'draft'),
    ('draft', 'part_received'),
    ('draft', 'received'),
    ('sent', 'draft'),
    ('sent', 'sent'),
    ('part_received', 'draft'),
    ('part_received', 'sent'),
    ('part_received', 'part_received'),
    ('part_received', 'cancelled'),
    ('received', 'draft'),
    ('received', 'sent'),
    ('received', 'part_received'),
    ('received', 'received'),
    ('received', 'cancelled'),
    ('cancelled', 'draft'),
    ('cancelled', 'sent'),
    ('cancelled', 'part_received'),
    ('cancelled', 'received'),
    ('cancelled', 'cancelled'),
])
def test_purchase_order_refused_moves(current, wanted):
    with pytest.raises(AcquisitionsRuleBroken):
        check_purchase_order_move(current, wanted)
