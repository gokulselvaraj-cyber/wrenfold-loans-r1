import pytest

from loans.accounts.errors import AccountsInputError
from loans.accounts.models import ChargeKind, MemberCharge, MemberPayment, ChargeWaiver, PaymentRefund


def make_charge_kind(**changes):
    values = {'id': 'CHA-1', 'code': 'AB1', 'label': 'Value', 'standard_pence': 100}
    values.update(changes)
    return ChargeKind(**values)


def test_charge_kind_takes_good_values():
    make_charge_kind().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('code', ''),
    ('code', 'AAAAAAAAAAAAA'),
    ('code', 'ab'),
    ('label', ''),
    ('label', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('standard_pence', -1),
])
def test_charge_kind_refuses_bad_values(field, value):
    with pytest.raises(AccountsInputError):
        make_charge_kind(**{field: value}).check()


def test_charge_kind_row_round_trip():
    charge_kind = make_charge_kind()
    assert ChargeKind.from_row(charge_kind.as_row()) == charge_kind


def make_member_charge(**changes):
    values = {'id': 'MEM-1', 'member_id': 'AB1', 'charge_kind_id': 'REF-1', 'amount_pence': 100, 'raised_on': '2026-01-05', 'status': 'open'}
    values.update(changes)
    return MemberCharge(**values)


def test_member_charge_takes_good_values():
    make_member_charge().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('member_id', ''),
    ('member_id', 'AAAAAAAAAAAAA'),
    ('member_id', 'ab'),
    ('charge_kind_id', ''),
    ('charge_kind_id', 'has space'),
    ('amount_pence', -1),
    ('raised_on', '2026-13-01'),
    ('raised_on', ''),
    ('status', 'unknown'),
])
def test_member_charge_refuses_bad_values(field, value):
    with pytest.raises(AccountsInputError):
        make_member_charge(**{field: value}).check()


def test_member_charge_row_round_trip():
    member_charge = make_member_charge()
    assert MemberCharge.from_row(member_charge.as_row()) == member_charge


def make_member_payment(**changes):
    values = {'id': 'MEM-1', 'member_id': 'AB1', 'amount_pence': 100, 'paid_on': '2026-01-05', 'method_code': 'AB1'}
    values.update(changes)
    return MemberPayment(**values)


def test_member_payment_takes_good_values():
    make_member_payment().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('member_id', ''),
    ('member_id', 'AAAAAAAAAAAAA'),
    ('member_id', 'ab'),
    ('amount_pence', -1),
    ('paid_on', '2026-13-01'),
    ('paid_on', ''),
    ('method_code', ''),
    ('method_code', 'AAAAAAAAA'),
    ('method_code', 'ab'),
])
def test_member_payment_refuses_bad_values(field, value):
    with pytest.raises(AccountsInputError):
        make_member_payment(**{field: value}).check()


def test_member_payment_row_round_trip():
    member_payment = make_member_payment()
    assert MemberPayment.from_row(member_payment.as_row()) == member_payment


def make_charge_waiver(**changes):
    values = {'id': 'CHA-1', 'member_charge_id': 'REF-1', 'reason_code': 'AB1', 'approved_by_role': 'AB1', 'waived_on': '2026-01-05'}
    values.update(changes)
    return ChargeWaiver(**values)


def test_charge_waiver_takes_good_values():
    make_charge_waiver().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('member_charge_id', ''),
    ('member_charge_id', 'has space'),
    ('reason_code', ''),
    ('reason_code', 'AAAAAAAAAAAAA'),
    ('reason_code', 'ab'),
    ('approved_by_role', ''),
    ('approved_by_role', 'AAAAAAAAAAAAA'),
    ('approved_by_role', 'ab'),
    ('waived_on', '2026-13-01'),
    ('waived_on', ''),
])
def test_charge_waiver_refuses_bad_values(field, value):
    with pytest.raises(AccountsInputError):
        make_charge_waiver(**{field: value}).check()


def test_charge_waiver_row_round_trip():
    charge_waiver = make_charge_waiver()
    assert ChargeWaiver.from_row(charge_waiver.as_row()) == charge_waiver


def make_payment_refund(**changes):
    values = {'id': 'PAY-1', 'member_payment_id': 'REF-1', 'amount_pence': 100, 'refunded_on': '2026-01-05'}
    values.update(changes)
    return PaymentRefund(**values)


def test_payment_refund_takes_good_values():
    make_payment_refund().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('member_payment_id', ''),
    ('member_payment_id', 'has space'),
    ('amount_pence', -1),
    ('refunded_on', '2026-13-01'),
    ('refunded_on', ''),
])
def test_payment_refund_refuses_bad_values(field, value):
    with pytest.raises(AccountsInputError):
        make_payment_refund(**{field: value}).check()


def test_payment_refund_row_round_trip():
    payment_refund = make_payment_refund()
    assert PaymentRefund.from_row(payment_refund.as_row()) == payment_refund
