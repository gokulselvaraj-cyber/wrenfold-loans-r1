import pytest

from loans.homeservice.errors import HomeserviceRuleBroken
from loans.homeservice.models import DriverShift, HomeReaderProfile
from loans.homeservice.rules import (
    MAX_ITEMS_PER_HOME_VISIT,
    MAX_STOPS_PER_DRIVER_SHIFT,
    check_home_visit_move,
    check_max_items_per_home_visit,
    check_max_stops_per_driver_shift,
)


def build_driver_shift(**changes):
    values = {'id': 'DRI-9', 'home_route_id': 'REF-1', 'shift_date': '2026-01-05', 'starts_at': '09:30', 'stops_planned': 1}
    values.update(changes)
    return DriverShift(**values)


def build_home_reader_profile(**changes):
    values = {'id': 'HOM-9', 'member_id': 'AB1', 'home_route_id': 'REF-1', 'large_print': True, 'audio': True, 'items_per_visit': 1}
    values.update(changes)
    return HomeReaderProfile(**values)


def test_max_items_per_home_visit_allows_the_value_itself():
    check_max_items_per_home_visit(build_home_reader_profile(items_per_visit=MAX_ITEMS_PER_HOME_VISIT))


def test_max_items_per_home_visit_refuses_one_past_it():
    with pytest.raises(HomeserviceRuleBroken):
        check_max_items_per_home_visit(build_home_reader_profile(items_per_visit=MAX_ITEMS_PER_HOME_VISIT + 1))


def test_max_stops_per_driver_shift_allows_the_value_itself():
    check_max_stops_per_driver_shift(build_driver_shift(stops_planned=MAX_STOPS_PER_DRIVER_SHIFT))


def test_max_stops_per_driver_shift_refuses_one_past_it():
    with pytest.raises(HomeserviceRuleBroken):
        check_max_stops_per_driver_shift(build_driver_shift(stops_planned=MAX_STOPS_PER_DRIVER_SHIFT + 1))


@pytest.mark.parametrize("current, wanted", [
    ('planned', 'made'),
    ('planned', 'missed'),
])
def test_home_visit_allowed_moves(current, wanted):
    check_home_visit_move(current, wanted)


@pytest.mark.parametrize("current, wanted", [
    ('planned', 'planned'),
    ('made', 'planned'),
    ('made', 'made'),
    ('made', 'missed'),
    ('missed', 'planned'),
    ('missed', 'made'),
    ('missed', 'missed'),
])
def test_home_visit_refused_moves(current, wanted):
    with pytest.raises(HomeserviceRuleBroken):
        check_home_visit_move(current, wanted)
