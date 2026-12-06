import pytest

from loans.shop.errors import ShopInputError
from loans.shop.models import Till, TillSession, SaleItem, Sale, SaleLine


def make_till(**changes):
    values = {'id': 'TIL-1', 'branch_id': 'REF-1', 'label': 'Value'}
    values.update(changes)
    return Till(**values)


def test_till_takes_good_values():
    make_till().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('branch_id', ''),
    ('branch_id', 'has space'),
    ('label', ''),
    ('label', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
])
def test_till_refuses_bad_values(field, value):
    with pytest.raises(ShopInputError):
        make_till(**{field: value}).check()


def test_till_row_round_trip():
    till = make_till()
    assert Till.from_row(till.as_row()) == till


def make_till_session(**changes):
    values = {'id': 'TIL-1', 'till_id': 'REF-1', 'opened_on': '2026-01-05', 'opening_float_pence': 100, 'status': 'open'}
    values.update(changes)
    return TillSession(**values)


def test_till_session_takes_good_values():
    make_till_session().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('till_id', ''),
    ('till_id', 'has space'),
    ('opened_on', '2026-13-01'),
    ('opened_on', ''),
    ('opening_float_pence', -1),
    ('status', 'unknown'),
])
def test_till_session_refuses_bad_values(field, value):
    with pytest.raises(ShopInputError):
        make_till_session(**{field: value}).check()


def test_till_session_row_round_trip():
    till_session = make_till_session()
    assert TillSession.from_row(till_session.as_row()) == till_session


def make_sale_item(**changes):
    values = {'id': 'SAL-1', 'code': 'AB1', 'label': 'Value', 'price_pence': 100, 'vat_band_code': 'AB1'}
    values.update(changes)
    return SaleItem(**values)


def test_sale_item_takes_good_values():
    make_sale_item().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('code', ''),
    ('code', 'AAAAAAAAAAAAA'),
    ('code', 'ab'),
    ('label', ''),
    ('label', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('price_pence', -1),
    ('vat_band_code', ''),
    ('vat_band_code', 'AAAAA'),
    ('vat_band_code', 'ab'),
])
def test_sale_item_refuses_bad_values(field, value):
    with pytest.raises(ShopInputError):
        make_sale_item(**{field: value}).check()


def test_sale_item_row_round_trip():
    sale_item = make_sale_item()
    assert SaleItem.from_row(sale_item.as_row()) == sale_item


def make_sale(**changes):
    values = {'id': 'SAL-1', 'till_session_id': 'REF-1', 'sold_on': '2026-01-05', 'total_pence': 100}
    values.update(changes)
    return Sale(**values)


def test_sale_takes_good_values():
    make_sale().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('till_session_id', ''),
    ('till_session_id', 'has space'),
    ('sold_on', '2026-13-01'),
    ('sold_on', ''),
    ('total_pence', -1),
])
def test_sale_refuses_bad_values(field, value):
    with pytest.raises(ShopInputError):
        make_sale(**{field: value}).check()


def test_sale_row_round_trip():
    sale = make_sale()
    assert Sale.from_row(sale.as_row()) == sale


def make_sale_line(**changes):
    values = {'id': 'SAL-1', 'sale_id': 'REF-1', 'sale_item_id': 'REF-1', 'quantity': 1}
    values.update(changes)
    return SaleLine(**values)


def test_sale_line_takes_good_values():
    make_sale_line().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('sale_id', ''),
    ('sale_id', 'has space'),
    ('sale_item_id', ''),
    ('sale_item_id', 'has space'),
    ('quantity', 0),
    ('quantity', 100),
])
def test_sale_line_refuses_bad_values(field, value):
    with pytest.raises(ShopInputError):
        make_sale_line(**{field: value}).check()


def test_sale_line_row_round_trip():
    sale_line = make_sale_line()
    assert SaleLine.from_row(sale_line.as_row()) == sale_line
