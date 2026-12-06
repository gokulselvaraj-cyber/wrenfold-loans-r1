import pytest

from loans.branches.errors import BranchesInputError
from loans.branches.models import Branch, OpeningSession, Closure, ServiceCounter, MobileStop


def make_branch(**changes):
    values = {'id': 'BRA-1', 'code': 'AB1', 'name': 'Value', 'region_code': 'AB1', 'opened_on': '2026-01-05', 'floor_area_m2': 20}
    values.update(changes)
    return Branch(**values)


def test_branch_takes_good_values():
    make_branch().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('code', ''),
    ('code', 'AAAAAAAAA'),
    ('code', 'ab'),
    ('name', ''),
    ('name', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('region_code', ''),
    ('region_code', 'AAAAAAAAA'),
    ('region_code', 'ab'),
    ('opened_on', '2026-13-01'),
    ('opened_on', ''),
    ('floor_area_m2', 19),
    ('floor_area_m2', 20001),
])
def test_branch_refuses_bad_values(field, value):
    with pytest.raises(BranchesInputError):
        make_branch(**{field: value}).check()


def test_branch_row_round_trip():
    branch = make_branch()
    assert Branch.from_row(branch.as_row()) == branch


def make_opening_session(**changes):
    values = {'id': 'OPE-1', 'branch_id': 'REF-1', 'weekday': 1, 'opens_at': '09:30', 'closes_at': '09:30'}
    values.update(changes)
    return OpeningSession(**values)


def test_opening_session_takes_good_values():
    make_opening_session().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('branch_id', ''),
    ('branch_id', 'has space'),
    ('weekday', -1),
    ('weekday', 7),
    ('opens_at', '25:00'),
    ('opens_at', '9.30'),
    ('closes_at', '25:00'),
    ('closes_at', '9.30'),
])
def test_opening_session_refuses_bad_values(field, value):
    with pytest.raises(BranchesInputError):
        make_opening_session(**{field: value}).check()


def test_opening_session_row_round_trip():
    opening_session = make_opening_session()
    assert OpeningSession.from_row(opening_session.as_row()) == opening_session


def make_closure(**changes):
    values = {'id': 'CLO-1', 'branch_id': 'REF-1', 'starts_on': '2026-01-05', 'ends_on': '2026-01-05', 'reason_code': 'AB1'}
    values.update(changes)
    return Closure(**values)


def test_closure_takes_good_values():
    make_closure().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('branch_id', ''),
    ('branch_id', 'has space'),
    ('starts_on', '2026-13-01'),
    ('starts_on', ''),
    ('ends_on', '2026-13-01'),
    ('ends_on', ''),
    ('reason_code', ''),
    ('reason_code', 'AAAAAAAAAAAAA'),
    ('reason_code', 'ab'),
])
def test_closure_refuses_bad_values(field, value):
    with pytest.raises(BranchesInputError):
        make_closure(**{field: value}).check()


def test_closure_row_round_trip():
    closure = make_closure()
    assert Closure.from_row(closure.as_row()) == closure


def make_service_counter(**changes):
    values = {'id': 'SER-1', 'branch_id': 'REF-1', 'label': 'Value', 'self_service': True}
    values.update(changes)
    return ServiceCounter(**values)


def test_service_counter_takes_good_values():
    make_service_counter().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('branch_id', ''),
    ('branch_id', 'has space'),
    ('label', ''),
    ('label', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('self_service', 'yes'),
])
def test_service_counter_refuses_bad_values(field, value):
    with pytest.raises(BranchesInputError):
        make_service_counter(**{field: value}).check()


def test_service_counter_row_round_trip():
    service_counter = make_service_counter()
    assert ServiceCounter.from_row(service_counter.as_row()) == service_counter


def make_mobile_stop(**changes):
    values = {'id': 'MOB-1', 'route_code': 'AB1', 'stop_label': 'Value', 'weekday': 1, 'arrives_at': '09:30', 'minutes_parked': 5}
    values.update(changes)
    return MobileStop(**values)


def test_mobile_stop_takes_good_values():
    make_mobile_stop().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('route_code', ''),
    ('route_code', 'AAAAAAAAA'),
    ('route_code', 'ab'),
    ('stop_label', ''),
    ('stop_label', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('weekday', -1),
    ('weekday', 7),
    ('arrives_at', '25:00'),
    ('arrives_at', '9.30'),
    ('minutes_parked', 4),
    ('minutes_parked', 241),
])
def test_mobile_stop_refuses_bad_values(field, value):
    with pytest.raises(BranchesInputError):
        make_mobile_stop(**{field: value}).check()


def test_mobile_stop_row_round_trip():
    mobile_stop = make_mobile_stop()
    assert MobileStop.from_row(mobile_stop.as_row()) == mobile_stop
