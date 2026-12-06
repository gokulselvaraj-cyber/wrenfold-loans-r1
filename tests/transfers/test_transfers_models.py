import pytest

from loans.transfers.errors import TransfersInputError
from loans.transfers.models import VanRun, TransferRequest, Crate, CrateLine, CrateReceipt


def make_van_run(**changes):
    values = {'id': 'VAN-1', 'route_code': 'AB1', 'run_date': '2026-01-05', 'departs_at': '09:30'}
    values.update(changes)
    return VanRun(**values)


def test_van_run_takes_good_values():
    make_van_run().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('route_code', ''),
    ('route_code', 'AAAAAAAAA'),
    ('route_code', 'ab'),
    ('run_date', '2026-13-01'),
    ('run_date', ''),
    ('departs_at', '25:00'),
    ('departs_at', '9.30'),
])
def test_van_run_refuses_bad_values(field, value):
    with pytest.raises(TransfersInputError):
        make_van_run(**{field: value}).check()


def test_van_run_row_round_trip():
    van_run = make_van_run()
    assert VanRun.from_row(van_run.as_row()) == van_run


def make_transfer_request(**changes):
    values = {'id': 'TRA-1', 'copy_id': 'REF-1', 'from_branch_id': 'REF-1', 'to_branch_id': 'REF-1', 'requested_on': '2026-01-05', 'status': 'requested'}
    values.update(changes)
    return TransferRequest(**values)


def test_transfer_request_takes_good_values():
    make_transfer_request().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('copy_id', ''),
    ('copy_id', 'has space'),
    ('from_branch_id', ''),
    ('from_branch_id', 'has space'),
    ('to_branch_id', ''),
    ('to_branch_id', 'has space'),
    ('requested_on', '2026-13-01'),
    ('requested_on', ''),
    ('status', 'unknown'),
])
def test_transfer_request_refuses_bad_values(field, value):
    with pytest.raises(TransfersInputError):
        make_transfer_request(**{field: value}).check()


def test_transfer_request_row_round_trip():
    transfer_request = make_transfer_request()
    assert TransferRequest.from_row(transfer_request.as_row()) == transfer_request


def make_crate(**changes):
    values = {'id': 'CRA-1', 'label': 'AB1', 'van_run_id': 'REF-1', 'from_branch_id': 'REF-1', 'to_branch_id': 'REF-1', 'sealed_on': '2026-01-05'}
    values.update(changes)
    return Crate(**values)


def test_crate_takes_good_values():
    make_crate().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('label', ''),
    ('label', 'AAAAAAAAAAAAA'),
    ('label', 'ab'),
    ('van_run_id', ''),
    ('van_run_id', 'has space'),
    ('from_branch_id', ''),
    ('from_branch_id', 'has space'),
    ('to_branch_id', ''),
    ('to_branch_id', 'has space'),
    ('sealed_on', '2026-13-01'),
    ('sealed_on', ''),
])
def test_crate_refuses_bad_values(field, value):
    with pytest.raises(TransfersInputError):
        make_crate(**{field: value}).check()


def test_crate_row_round_trip():
    crate = make_crate()
    assert Crate.from_row(crate.as_row()) == crate


def make_crate_line(**changes):
    values = {'id': 'CRA-1', 'crate_id': 'REF-1', 'transfer_request_id': 'REF-1'}
    values.update(changes)
    return CrateLine(**values)


def test_crate_line_takes_good_values():
    make_crate_line().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('crate_id', ''),
    ('crate_id', 'has space'),
    ('transfer_request_id', ''),
    ('transfer_request_id', 'has space'),
])
def test_crate_line_refuses_bad_values(field, value):
    with pytest.raises(TransfersInputError):
        make_crate_line(**{field: value}).check()


def test_crate_line_row_round_trip():
    crate_line = make_crate_line()
    assert CrateLine.from_row(crate_line.as_row()) == crate_line


def make_crate_receipt(**changes):
    values = {'id': 'CRA-1', 'crate_id': 'REF-1', 'received_on': '2026-01-05', 'lines_found': 1}
    values.update(changes)
    return CrateReceipt(**values)


def test_crate_receipt_takes_good_values():
    make_crate_receipt().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('crate_id', ''),
    ('crate_id', 'has space'),
    ('received_on', '2026-13-01'),
    ('received_on', ''),
    ('lines_found', -1),
    ('lines_found', 501),
])
def test_crate_receipt_refuses_bad_values(field, value):
    with pytest.raises(TransfersInputError):
        make_crate_receipt(**{field: value}).check()


def test_crate_receipt_row_round_trip():
    crate_receipt = make_crate_receipt()
    assert CrateReceipt.from_row(crate_receipt.as_row()) == crate_receipt
