import pytest

from loans.volunteers.errors import VolunteersInputError
from loans.volunteers.models import VolunteerRole, VolunteerShift, ShiftSignup, TrainingModule, TrainingRecord


def make_volunteer_role(**changes):
    values = {'id': 'VOL-1', 'code': 'AB1', 'label': 'Value', 'needs_check': True}
    values.update(changes)
    return VolunteerRole(**values)


def test_volunteer_role_takes_good_values():
    make_volunteer_role().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('code', ''),
    ('code', 'AAAAAAAAAAAAA'),
    ('code', 'ab'),
    ('label', ''),
    ('label', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('needs_check', 'yes'),
])
def test_volunteer_role_refuses_bad_values(field, value):
    with pytest.raises(VolunteersInputError):
        make_volunteer_role(**{field: value}).check()


def test_volunteer_role_row_round_trip():
    volunteer_role = make_volunteer_role()
    assert VolunteerRole.from_row(volunteer_role.as_row()) == volunteer_role


def make_volunteer_shift(**changes):
    values = {'id': 'VOL-1', 'volunteer_role_id': 'REF-1', 'branch_id': 'REF-1', 'shift_date': '2026-01-05', 'starts_at': '09:30', 'hours': 1}
    values.update(changes)
    return VolunteerShift(**values)


def test_volunteer_shift_takes_good_values():
    make_volunteer_shift().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('volunteer_role_id', ''),
    ('volunteer_role_id', 'has space'),
    ('branch_id', ''),
    ('branch_id', 'has space'),
    ('shift_date', '2026-13-01'),
    ('shift_date', ''),
    ('starts_at', '25:00'),
    ('starts_at', '9.30'),
    ('hours', 0),
    ('hours', 9),
])
def test_volunteer_shift_refuses_bad_values(field, value):
    with pytest.raises(VolunteersInputError):
        make_volunteer_shift(**{field: value}).check()


def test_volunteer_shift_row_round_trip():
    volunteer_shift = make_volunteer_shift()
    assert VolunteerShift.from_row(volunteer_shift.as_row()) == volunteer_shift


def make_shift_signup(**changes):
    values = {'id': 'SHI-1', 'volunteer_shift_id': 'REF-1', 'volunteer_ref': 'AB1', 'signed_up_on': '2026-01-05'}
    values.update(changes)
    return ShiftSignup(**values)


def test_shift_signup_takes_good_values():
    make_shift_signup().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('volunteer_shift_id', ''),
    ('volunteer_shift_id', 'has space'),
    ('volunteer_ref', ''),
    ('volunteer_ref', 'AAAAAAAAAAAAA'),
    ('volunteer_ref', 'ab'),
    ('signed_up_on', '2026-13-01'),
    ('signed_up_on', ''),
])
def test_shift_signup_refuses_bad_values(field, value):
    with pytest.raises(VolunteersInputError):
        make_shift_signup(**{field: value}).check()


def test_shift_signup_row_round_trip():
    shift_signup = make_shift_signup()
    assert ShiftSignup.from_row(shift_signup.as_row()) == shift_signup


def make_training_module(**changes):
    values = {'id': 'TRA-1', 'code': 'AB1', 'label': 'Value', 'valid_months': 1}
    values.update(changes)
    return TrainingModule(**values)


def test_training_module_takes_good_values():
    make_training_module().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('code', ''),
    ('code', 'AAAAAAAAAAAAA'),
    ('code', 'ab'),
    ('label', ''),
    ('label', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('valid_months', 0),
    ('valid_months', 61),
])
def test_training_module_refuses_bad_values(field, value):
    with pytest.raises(VolunteersInputError):
        make_training_module(**{field: value}).check()


def test_training_module_row_round_trip():
    training_module = make_training_module()
    assert TrainingModule.from_row(training_module.as_row()) == training_module


def make_training_record(**changes):
    values = {'id': 'TRA-1', 'training_module_id': 'REF-1', 'volunteer_ref': 'AB1', 'completed_on': '2026-01-05'}
    values.update(changes)
    return TrainingRecord(**values)


def test_training_record_takes_good_values():
    make_training_record().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('training_module_id', ''),
    ('training_module_id', 'has space'),
    ('volunteer_ref', ''),
    ('volunteer_ref', 'AAAAAAAAAAAAA'),
    ('volunteer_ref', 'ab'),
    ('completed_on', '2026-13-01'),
    ('completed_on', ''),
])
def test_training_record_refuses_bad_values(field, value):
    with pytest.raises(VolunteersInputError):
        make_training_record(**{field: value}).check()


def test_training_record_row_round_trip():
    training_record = make_training_record()
    assert TrainingRecord.from_row(training_record.as_row()) == training_record
