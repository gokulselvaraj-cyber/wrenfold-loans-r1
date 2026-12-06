import pytest

from loans.volunteers.errors import VolunteersRuleBroken
from loans.volunteers.models import VolunteerShift
from loans.volunteers.rules import (
    MAX_SIGNUPS_PER_SHIFT,
    MAX_VOLUNTEER_SHIFT_HOURS,
    check_max_signups_per_shift,
    check_max_volunteer_shift_hours,
)


def build_volunteer_shift(**changes):
    values = {'id': 'VOL-9', 'volunteer_role_id': 'REF-1', 'branch_id': 'REF-1', 'shift_date': '2026-01-05', 'starts_at': '09:30', 'hours': 1}
    values.update(changes)
    return VolunteerShift(**values)


def test_max_volunteer_shift_hours_allows_the_value_itself():
    check_max_volunteer_shift_hours(build_volunteer_shift(hours=MAX_VOLUNTEER_SHIFT_HOURS))


def test_max_volunteer_shift_hours_refuses_one_past_it():
    with pytest.raises(VolunteersRuleBroken):
        check_max_volunteer_shift_hours(build_volunteer_shift(hours=MAX_VOLUNTEER_SHIFT_HOURS + 1))


def test_max_signups_per_shift_allows_up_to_the_limit():
    check_max_signups_per_shift(MAX_SIGNUPS_PER_SHIFT - 1)


def test_max_signups_per_shift_stops_at_the_limit():
    with pytest.raises(VolunteersRuleBroken):
        check_max_signups_per_shift(MAX_SIGNUPS_PER_SHIFT)
