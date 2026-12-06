import pytest

from loans.accounts.errors import AccountsRuleBroken
from loans.accounts.models import MemberCharge, PaymentRefund
from loans.accounts.rules import (
    MAX_DESK_REFUND_PENCE,
    MAX_SINGLE_CHARGE_PENCE,
    check_max_desk_refund_pence,
    check_max_single_charge_pence,
    check_member_charge_move,
)


def build_member_charge(**changes):
    values = {'id': 'MEM-9', 'member_id': 'AB1', 'charge_kind_id': 'REF-1', 'amount_pence': 100, 'raised_on': '2026-01-05', 'status': 'open'}
    values.update(changes)
    return MemberCharge(**values)


def build_payment_refund(**changes):
    values = {'id': 'PAY-9', 'member_payment_id': 'REF-1', 'amount_pence': 100, 'refunded_on': '2026-01-05'}
    values.update(changes)
    return PaymentRefund(**values)


def test_max_single_charge_pence_allows_the_value_itself():
    check_max_single_charge_pence(build_member_charge(amount_pence=MAX_SINGLE_CHARGE_PENCE))


def test_max_single_charge_pence_refuses_one_past_it():
    with pytest.raises(AccountsRuleBroken):
        check_max_single_charge_pence(build_member_charge(amount_pence=MAX_SINGLE_CHARGE_PENCE + 1))


def test_max_desk_refund_pence_allows_the_value_itself():
    check_max_desk_refund_pence(build_payment_refund(amount_pence=MAX_DESK_REFUND_PENCE))


def test_max_desk_refund_pence_refuses_one_past_it():
    with pytest.raises(AccountsRuleBroken):
        check_max_desk_refund_pence(build_payment_refund(amount_pence=MAX_DESK_REFUND_PENCE + 1))


@pytest.mark.parametrize("current, wanted", [
    ('open', 'paid'),
    ('open', 'waived'),
    ('open', 'written_off'),
])
def test_member_charge_allowed_moves(current, wanted):
    check_member_charge_move(current, wanted)


@pytest.mark.parametrize("current, wanted", [
    ('open', 'open'),
    ('paid', 'open'),
    ('paid', 'paid'),
    ('paid', 'waived'),
    ('paid', 'written_off'),
    ('waived', 'open'),
    ('waived', 'paid'),
    ('waived', 'waived'),
    ('waived', 'written_off'),
    ('written_off', 'open'),
    ('written_off', 'paid'),
    ('written_off', 'waived'),
    ('written_off', 'written_off'),
])
def test_member_charge_refused_moves(current, wanted):
    with pytest.raises(AccountsRuleBroken):
        check_member_charge_move(current, wanted)
