import pytest

from loans.interlending.errors import InterlendingInputError
from loans.interlending.models import PartnerLibrary, LendingRequest, OutboundParcel, InboundParcel, PartnerInvoice


def make_partner_library(**changes):
    values = {'id': 'PAR-1', 'code': 'AB1', 'name': 'Value', 'network_code': 'AB1'}
    values.update(changes)
    return PartnerLibrary(**values)


def test_partner_library_takes_good_values():
    make_partner_library().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('code', ''),
    ('code', 'AAAAAAAAA'),
    ('code', 'ab'),
    ('name', ''),
    ('name', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('network_code', ''),
    ('network_code', 'AAAAAAAAA'),
    ('network_code', 'ab'),
])
def test_partner_library_refuses_bad_values(field, value):
    with pytest.raises(InterlendingInputError):
        make_partner_library(**{field: value}).check()


def test_partner_library_row_round_trip():
    partner_library = make_partner_library()
    assert PartnerLibrary.from_row(partner_library.as_row()) == partner_library


def make_lending_request(**changes):
    values = {'id': 'LEN-1', 'partner_library_id': 'REF-1', 'edition_id': 'REF-1', 'member_id': 'AB1', 'requested_on': '2026-01-05', 'status': 'requested'}
    values.update(changes)
    return LendingRequest(**values)


def test_lending_request_takes_good_values():
    make_lending_request().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('partner_library_id', ''),
    ('partner_library_id', 'has space'),
    ('edition_id', ''),
    ('edition_id', 'has space'),
    ('member_id', ''),
    ('member_id', 'AAAAAAAAAAAAA'),
    ('member_id', 'ab'),
    ('requested_on', '2026-13-01'),
    ('requested_on', ''),
    ('status', 'unknown'),
])
def test_lending_request_refuses_bad_values(field, value):
    with pytest.raises(InterlendingInputError):
        make_lending_request(**{field: value}).check()


def test_lending_request_row_round_trip():
    lending_request = make_lending_request()
    assert LendingRequest.from_row(lending_request.as_row()) == lending_request


def make_outbound_parcel(**changes):
    values = {'id': 'OUT-1', 'lending_request_id': 'REF-1', 'sent_on': '2026-01-05', 'carrier_code': 'AB1', 'carrier_ref': 'AB1'}
    values.update(changes)
    return OutboundParcel(**values)


def test_outbound_parcel_takes_good_values():
    make_outbound_parcel().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('lending_request_id', ''),
    ('lending_request_id', 'has space'),
    ('sent_on', '2026-13-01'),
    ('sent_on', ''),
    ('carrier_code', ''),
    ('carrier_code', 'AAAAAAAAA'),
    ('carrier_code', 'ab'),
    ('carrier_ref', ''),
    ('carrier_ref', 'AAAAAAAAAAAAAAAAAAAAAAAAA'),
    ('carrier_ref', 'ab'),
])
def test_outbound_parcel_refuses_bad_values(field, value):
    with pytest.raises(InterlendingInputError):
        make_outbound_parcel(**{field: value}).check()


def test_outbound_parcel_row_round_trip():
    outbound_parcel = make_outbound_parcel()
    assert OutboundParcel.from_row(outbound_parcel.as_row()) == outbound_parcel


def make_inbound_parcel(**changes):
    values = {'id': 'INB-1', 'lending_request_id': 'REF-1', 'received_on': '2026-01-05', 'carrier_code': 'AB1'}
    values.update(changes)
    return InboundParcel(**values)


def test_inbound_parcel_takes_good_values():
    make_inbound_parcel().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('lending_request_id', ''),
    ('lending_request_id', 'has space'),
    ('received_on', '2026-13-01'),
    ('received_on', ''),
    ('carrier_code', ''),
    ('carrier_code', 'AAAAAAAAA'),
    ('carrier_code', 'ab'),
])
def test_inbound_parcel_refuses_bad_values(field, value):
    with pytest.raises(InterlendingInputError):
        make_inbound_parcel(**{field: value}).check()


def test_inbound_parcel_row_round_trip():
    inbound_parcel = make_inbound_parcel()
    assert InboundParcel.from_row(inbound_parcel.as_row()) == inbound_parcel


def make_partner_invoice(**changes):
    values = {'id': 'PAR-1', 'partner_library_id': 'REF-1', 'invoice_ref': 'AB1', 'invoiced_on': '2026-01-05', 'amount_pence': 100}
    values.update(changes)
    return PartnerInvoice(**values)


def test_partner_invoice_takes_good_values():
    make_partner_invoice().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('partner_library_id', ''),
    ('partner_library_id', 'has space'),
    ('invoice_ref', ''),
    ('invoice_ref', 'AAAAAAAAAAAAAAAAAAAAA'),
    ('invoice_ref', 'ab'),
    ('invoiced_on', '2026-13-01'),
    ('invoiced_on', ''),
    ('amount_pence', -1),
])
def test_partner_invoice_refuses_bad_values(field, value):
    with pytest.raises(InterlendingInputError):
        make_partner_invoice(**{field: value}).check()


def test_partner_invoice_row_round_trip():
    partner_invoice = make_partner_invoice()
    assert PartnerInvoice.from_row(partner_invoice.as_row()) == partner_invoice
