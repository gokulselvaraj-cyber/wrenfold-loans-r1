import pytest

from loans.publicpc.errors import PublicpcInputError
from loans.publicpc.models import PublicComputer, ComputerBooking, PrintPriceBand, PrintJob, PrintAllowance


def make_public_computer(**changes):
    values = {'id': 'PUB-1', 'branch_id': 'REF-1', 'asset_tag': 'AB1', 'accessible': True}
    values.update(changes)
    return PublicComputer(**values)


def test_public_computer_takes_good_values():
    make_public_computer().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('branch_id', ''),
    ('branch_id', 'has space'),
    ('asset_tag', ''),
    ('asset_tag', 'AAAAAAAAAAAAAAAAA'),
    ('asset_tag', 'ab'),
    ('accessible', 'yes'),
])
def test_public_computer_refuses_bad_values(field, value):
    with pytest.raises(PublicpcInputError):
        make_public_computer(**{field: value}).check()


def test_public_computer_row_round_trip():
    public_computer = make_public_computer()
    assert PublicComputer.from_row(public_computer.as_row()) == public_computer


def make_computer_booking(**changes):
    values = {'id': 'COM-1', 'public_computer_id': 'REF-1', 'member_id': 'AB1', 'booked_for': '2026-01-05', 'starts_at': '09:30', 'minutes': 15}
    values.update(changes)
    return ComputerBooking(**values)


def test_computer_booking_takes_good_values():
    make_computer_booking().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('public_computer_id', ''),
    ('public_computer_id', 'has space'),
    ('member_id', ''),
    ('member_id', 'AAAAAAAAAAAAA'),
    ('member_id', 'ab'),
    ('booked_for', '2026-13-01'),
    ('booked_for', ''),
    ('starts_at', '25:00'),
    ('starts_at', '9.30'),
    ('minutes', 14),
    ('minutes', 241),
])
def test_computer_booking_refuses_bad_values(field, value):
    with pytest.raises(PublicpcInputError):
        make_computer_booking(**{field: value}).check()


def test_computer_booking_row_round_trip():
    computer_booking = make_computer_booking()
    assert ComputerBooking.from_row(computer_booking.as_row()) == computer_booking


def make_print_price_band(**changes):
    values = {'id': 'PRI-1', 'code': 'AB1', 'label': 'Value', 'pence_per_page': 100}
    values.update(changes)
    return PrintPriceBand(**values)


def test_print_price_band_takes_good_values():
    make_print_price_band().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('code', ''),
    ('code', 'AAAAAAAAA'),
    ('code', 'ab'),
    ('label', ''),
    ('label', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('pence_per_page', -1),
])
def test_print_price_band_refuses_bad_values(field, value):
    with pytest.raises(PublicpcInputError):
        make_print_price_band(**{field: value}).check()


def test_print_price_band_row_round_trip():
    print_price_band = make_print_price_band()
    assert PrintPriceBand.from_row(print_price_band.as_row()) == print_price_band


def make_print_job(**changes):
    values = {'id': 'PRI-1', 'public_computer_id': 'REF-1', 'print_price_band_id': 'REF-1', 'pages': 1, 'printed_on': '2026-01-05'}
    values.update(changes)
    return PrintJob(**values)


def test_print_job_takes_good_values():
    make_print_job().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('public_computer_id', ''),
    ('public_computer_id', 'has space'),
    ('print_price_band_id', ''),
    ('print_price_band_id', 'has space'),
    ('pages', 0),
    ('pages', 501),
    ('printed_on', '2026-13-01'),
    ('printed_on', ''),
])
def test_print_job_refuses_bad_values(field, value):
    with pytest.raises(PublicpcInputError):
        make_print_job(**{field: value}).check()


def test_print_job_row_round_trip():
    print_job = make_print_job()
    assert PrintJob.from_row(print_job.as_row()) == print_job


def make_print_allowance(**changes):
    values = {'id': 'PRI-1', 'member_id': 'AB1', 'allowance_month': 'AB1', 'free_pages': 1}
    values.update(changes)
    return PrintAllowance(**values)


def test_print_allowance_takes_good_values():
    make_print_allowance().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('member_id', ''),
    ('member_id', 'AAAAAAAAAAAAA'),
    ('member_id', 'ab'),
    ('allowance_month', ''),
    ('allowance_month', 'AAAAAAAA'),
    ('allowance_month', 'ab'),
    ('free_pages', -1),
    ('free_pages', 201),
])
def test_print_allowance_refuses_bad_values(field, value):
    with pytest.raises(PublicpcInputError):
        make_print_allowance(**{field: value}).check()


def test_print_allowance_row_round_trip():
    print_allowance = make_print_allowance()
    assert PrintAllowance.from_row(print_allowance.as_row()) == print_allowance
