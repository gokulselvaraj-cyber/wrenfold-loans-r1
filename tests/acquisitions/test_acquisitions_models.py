import pytest

from loans.acquisitions.errors import AcquisitionsInputError
from loans.acquisitions.models import Supplier, Fund, PurchaseOrder, OrderLine, SupplierInvoice


def make_supplier(**changes):
    values = {'id': 'SUP-1', 'name': 'Value', 'account_ref': 'AB1', 'country_code': 'AB'}
    values.update(changes)
    return Supplier(**values)


def test_supplier_takes_good_values():
    make_supplier().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('name', ''),
    ('name', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('account_ref', ''),
    ('account_ref', 'AAAAAAAAAAAAAAAAA'),
    ('account_ref', 'ab'),
    ('country_code', ''),
    ('country_code', 'AAA'),
    ('country_code', 'ab'),
])
def test_supplier_refuses_bad_values(field, value):
    with pytest.raises(AcquisitionsInputError):
        make_supplier(**{field: value}).check()


def test_supplier_row_round_trip():
    supplier = make_supplier()
    assert Supplier.from_row(supplier.as_row()) == supplier


def make_fund(**changes):
    values = {'id': 'FUN-1', 'code': 'AB1', 'label': 'Value', 'fund_year': 2000, 'allocation_pence': 100}
    values.update(changes)
    return Fund(**values)


def test_fund_takes_good_values():
    make_fund().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('code', ''),
    ('code', 'AAAAAAAAA'),
    ('code', 'ab'),
    ('label', ''),
    ('label', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('fund_year', 1999),
    ('fund_year', 2101),
    ('allocation_pence', -1),
])
def test_fund_refuses_bad_values(field, value):
    with pytest.raises(AcquisitionsInputError):
        make_fund(**{field: value}).check()


def test_fund_row_round_trip():
    fund = make_fund()
    assert Fund.from_row(fund.as_row()) == fund


def make_purchase_order(**changes):
    values = {'id': 'PUR-1', 'supplier_id': 'REF-1', 'fund_id': 'REF-1', 'ordered_on': '2026-01-05', 'status': 'draft'}
    values.update(changes)
    return PurchaseOrder(**values)


def test_purchase_order_takes_good_values():
    make_purchase_order().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('supplier_id', ''),
    ('supplier_id', 'has space'),
    ('fund_id', ''),
    ('fund_id', 'has space'),
    ('ordered_on', '2026-13-01'),
    ('ordered_on', ''),
    ('status', 'unknown'),
])
def test_purchase_order_refuses_bad_values(field, value):
    with pytest.raises(AcquisitionsInputError):
        make_purchase_order(**{field: value}).check()


def test_purchase_order_row_round_trip():
    purchase_order = make_purchase_order()
    assert PurchaseOrder.from_row(purchase_order.as_row()) == purchase_order


def make_order_line(**changes):
    values = {'id': 'ORD-1', 'purchase_order_id': 'REF-1', 'edition_id': 'REF-1', 'quantity': 1, 'unit_price_pence': 100}
    values.update(changes)
    return OrderLine(**values)


def test_order_line_takes_good_values():
    make_order_line().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('purchase_order_id', ''),
    ('purchase_order_id', 'has space'),
    ('edition_id', ''),
    ('edition_id', 'has space'),
    ('quantity', 0),
    ('quantity', 501),
    ('unit_price_pence', -1),
])
def test_order_line_refuses_bad_values(field, value):
    with pytest.raises(AcquisitionsInputError):
        make_order_line(**{field: value}).check()


def test_order_line_row_round_trip():
    order_line = make_order_line()
    assert OrderLine.from_row(order_line.as_row()) == order_line


def make_supplier_invoice(**changes):
    values = {'id': 'SUP-1', 'purchase_order_id': 'REF-1', 'supplier_ref': 'AB1', 'invoiced_on': '2026-01-05', 'amount_pence': 100}
    values.update(changes)
    return SupplierInvoice(**values)


def test_supplier_invoice_takes_good_values():
    make_supplier_invoice().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('purchase_order_id', ''),
    ('purchase_order_id', 'has space'),
    ('supplier_ref', ''),
    ('supplier_ref', 'AAAAAAAAAAAAAAAAAAAAA'),
    ('supplier_ref', 'ab'),
    ('invoiced_on', '2026-13-01'),
    ('invoiced_on', ''),
    ('amount_pence', -1),
])
def test_supplier_invoice_refuses_bad_values(field, value):
    with pytest.raises(AcquisitionsInputError):
        make_supplier_invoice(**{field: value}).check()


def test_supplier_invoice_row_round_trip():
    supplier_invoice = make_supplier_invoice()
    assert SupplierInvoice.from_row(supplier_invoice.as_row()) == supplier_invoice
