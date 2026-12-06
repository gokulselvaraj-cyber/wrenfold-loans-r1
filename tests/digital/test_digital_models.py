import pytest

from loans.digital.errors import DigitalInputError
from loans.digital.models import DigitalLicence, DigitalLending, ReaderDevice, LicenceWaitlist, LicenceUsage


def make_digital_licence(**changes):
    values = {'id': 'DIG-1', 'edition_id': 'REF-1', 'supplier_id': 'REF-1', 'model_code': 'AB1', 'concurrent_readers': 1, 'expires_on': '2026-01-05'}
    values.update(changes)
    return DigitalLicence(**values)


def test_digital_licence_takes_good_values():
    make_digital_licence().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('edition_id', ''),
    ('edition_id', 'has space'),
    ('supplier_id', ''),
    ('supplier_id', 'has space'),
    ('model_code', ''),
    ('model_code', 'AAAAAAAAA'),
    ('model_code', 'ab'),
    ('concurrent_readers', 0),
    ('concurrent_readers', 101),
    ('expires_on', '2026-13-01'),
    ('expires_on', ''),
])
def test_digital_licence_refuses_bad_values(field, value):
    with pytest.raises(DigitalInputError):
        make_digital_licence(**{field: value}).check()


def test_digital_licence_row_round_trip():
    digital_licence = make_digital_licence()
    assert DigitalLicence.from_row(digital_licence.as_row()) == digital_licence


def make_digital_lending(**changes):
    values = {'id': 'DIG-1', 'digital_licence_id': 'REF-1', 'member_id': 'AB1', 'started_on': '2026-01-05', 'ends_on': '2026-01-05'}
    values.update(changes)
    return DigitalLending(**values)


def test_digital_lending_takes_good_values():
    make_digital_lending().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('digital_licence_id', ''),
    ('digital_licence_id', 'has space'),
    ('member_id', ''),
    ('member_id', 'AAAAAAAAAAAAA'),
    ('member_id', 'ab'),
    ('started_on', '2026-13-01'),
    ('started_on', ''),
    ('ends_on', '2026-13-01'),
    ('ends_on', ''),
])
def test_digital_lending_refuses_bad_values(field, value):
    with pytest.raises(DigitalInputError):
        make_digital_lending(**{field: value}).check()


def test_digital_lending_row_round_trip():
    digital_lending = make_digital_lending()
    assert DigitalLending.from_row(digital_lending.as_row()) == digital_lending


def make_reader_device(**changes):
    values = {'id': 'REA-1', 'member_id': 'AB1', 'platform_code': 'AB1', 'registered_on': '2026-01-05'}
    values.update(changes)
    return ReaderDevice(**values)


def test_reader_device_takes_good_values():
    make_reader_device().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('member_id', ''),
    ('member_id', 'AAAAAAAAAAAAA'),
    ('member_id', 'ab'),
    ('platform_code', ''),
    ('platform_code', 'AAAAAAAAA'),
    ('platform_code', 'ab'),
    ('registered_on', '2026-13-01'),
    ('registered_on', ''),
])
def test_reader_device_refuses_bad_values(field, value):
    with pytest.raises(DigitalInputError):
        make_reader_device(**{field: value}).check()


def test_reader_device_row_round_trip():
    reader_device = make_reader_device()
    assert ReaderDevice.from_row(reader_device.as_row()) == reader_device


def make_licence_waitlist(**changes):
    values = {'id': 'LIC-1', 'digital_licence_id': 'REF-1', 'member_id': 'AB1', 'joined_on': '2026-01-05'}
    values.update(changes)
    return LicenceWaitlist(**values)


def test_licence_waitlist_takes_good_values():
    make_licence_waitlist().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('digital_licence_id', ''),
    ('digital_licence_id', 'has space'),
    ('member_id', ''),
    ('member_id', 'AAAAAAAAAAAAA'),
    ('member_id', 'ab'),
    ('joined_on', '2026-13-01'),
    ('joined_on', ''),
])
def test_licence_waitlist_refuses_bad_values(field, value):
    with pytest.raises(DigitalInputError):
        make_licence_waitlist(**{field: value}).check()


def test_licence_waitlist_row_round_trip():
    licence_waitlist = make_licence_waitlist()
    assert LicenceWaitlist.from_row(licence_waitlist.as_row()) == licence_waitlist


def make_licence_usage(**changes):
    values = {'id': 'LIC-1', 'digital_licence_id': 'REF-1', 'usage_month': 'AB1', 'lendings_counted': 1}
    values.update(changes)
    return LicenceUsage(**values)


def test_licence_usage_takes_good_values():
    make_licence_usage().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('digital_licence_id', ''),
    ('digital_licence_id', 'has space'),
    ('usage_month', ''),
    ('usage_month', 'AAAAAAAA'),
    ('usage_month', 'ab'),
    ('lendings_counted', -1),
    ('lendings_counted', 100001),
])
def test_licence_usage_refuses_bad_values(field, value):
    with pytest.raises(DigitalInputError):
        make_licence_usage(**{field: value}).check()


def test_licence_usage_row_round_trip():
    licence_usage = make_licence_usage()
    assert LicenceUsage.from_row(licence_usage.as_row()) == licence_usage
