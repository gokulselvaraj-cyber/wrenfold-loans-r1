import pytest

from loans.homeservice.errors import HomeserviceInputError
from loans.homeservice.models import HomeRoute, HomeReaderProfile, HomeVisit, VisitItem, DriverShift


def make_home_route(**changes):
    values = {'id': 'HOM-1', 'code': 'AB1', 'label': 'Value', 'weekday': 1}
    values.update(changes)
    return HomeRoute(**values)


def test_home_route_takes_good_values():
    make_home_route().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('code', ''),
    ('code', 'AAAAAAAAA'),
    ('code', 'ab'),
    ('label', ''),
    ('label', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('weekday', -1),
    ('weekday', 7),
])
def test_home_route_refuses_bad_values(field, value):
    with pytest.raises(HomeserviceInputError):
        make_home_route(**{field: value}).check()


def test_home_route_row_round_trip():
    home_route = make_home_route()
    assert HomeRoute.from_row(home_route.as_row()) == home_route


def make_home_reader_profile(**changes):
    values = {'id': 'HOM-1', 'member_id': 'AB1', 'home_route_id': 'REF-1', 'large_print': True, 'audio': True, 'items_per_visit': 1}
    values.update(changes)
    return HomeReaderProfile(**values)


def test_home_reader_profile_takes_good_values():
    make_home_reader_profile().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('member_id', ''),
    ('member_id', 'AAAAAAAAAAAAA'),
    ('member_id', 'ab'),
    ('home_route_id', ''),
    ('home_route_id', 'has space'),
    ('large_print', 'yes'),
    ('audio', 'yes'),
    ('items_per_visit', 0),
    ('items_per_visit', 21),
])
def test_home_reader_profile_refuses_bad_values(field, value):
    with pytest.raises(HomeserviceInputError):
        make_home_reader_profile(**{field: value}).check()


def test_home_reader_profile_row_round_trip():
    home_reader_profile = make_home_reader_profile()
    assert HomeReaderProfile.from_row(home_reader_profile.as_row()) == home_reader_profile


def make_home_visit(**changes):
    values = {'id': 'HOM-1', 'home_route_id': 'REF-1', 'home_reader_profile_id': 'REF-1', 'visit_date': '2026-01-05', 'status': 'planned'}
    values.update(changes)
    return HomeVisit(**values)


def test_home_visit_takes_good_values():
    make_home_visit().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('home_route_id', ''),
    ('home_route_id', 'has space'),
    ('home_reader_profile_id', ''),
    ('home_reader_profile_id', 'has space'),
    ('visit_date', '2026-13-01'),
    ('visit_date', ''),
    ('status', 'unknown'),
])
def test_home_visit_refuses_bad_values(field, value):
    with pytest.raises(HomeserviceInputError):
        make_home_visit(**{field: value}).check()


def test_home_visit_row_round_trip():
    home_visit = make_home_visit()
    assert HomeVisit.from_row(home_visit.as_row()) == home_visit


def make_visit_item(**changes):
    values = {'id': 'VIS-1', 'home_visit_id': 'REF-1', 'copy_id': 'REF-1'}
    values.update(changes)
    return VisitItem(**values)


def test_visit_item_takes_good_values():
    make_visit_item().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('home_visit_id', ''),
    ('home_visit_id', 'has space'),
    ('copy_id', ''),
    ('copy_id', 'has space'),
])
def test_visit_item_refuses_bad_values(field, value):
    with pytest.raises(HomeserviceInputError):
        make_visit_item(**{field: value}).check()


def test_visit_item_row_round_trip():
    visit_item = make_visit_item()
    assert VisitItem.from_row(visit_item.as_row()) == visit_item


def make_driver_shift(**changes):
    values = {'id': 'DRI-1', 'home_route_id': 'REF-1', 'shift_date': '2026-01-05', 'starts_at': '09:30', 'stops_planned': 1}
    values.update(changes)
    return DriverShift(**values)


def test_driver_shift_takes_good_values():
    make_driver_shift().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('home_route_id', ''),
    ('home_route_id', 'has space'),
    ('shift_date', '2026-13-01'),
    ('shift_date', ''),
    ('starts_at', '25:00'),
    ('starts_at', '9.30'),
    ('stops_planned', 0),
    ('stops_planned', 41),
])
def test_driver_shift_refuses_bad_values(field, value):
    with pytest.raises(HomeserviceInputError):
        make_driver_shift(**{field: value}).check()


def test_driver_shift_row_round_trip():
    driver_shift = make_driver_shift()
    assert DriverShift.from_row(driver_shift.as_row()) == driver_shift
