from datetime import date, timedelta

import pytest

from loans.programmes.errors import ProgrammesRuleBroken
from loans.programmes.models import Programme
from loans.programmes.rules import (
    MAX_BOOKINGS_PER_SESSION,
    MAX_PROGRAMME_DAYS,
    check_max_bookings_per_session,
    check_max_programme_days,
    check_programme_booking_move,
)

START = date.fromisoformat('2026-01-05')


def build_programme(**changes):
    values = {'id': 'PRO-9', 'title': 'Value', 'audience_code': 'AB1', 'branch_id': 'REF-1', 'starts_on': '2026-01-05', 'ends_on': '2026-01-05'}
    values.update(changes)
    return Programme(**values)


def test_max_bookings_per_session_allows_up_to_the_limit():
    check_max_bookings_per_session(MAX_BOOKINGS_PER_SESSION - 1)


def test_max_bookings_per_session_stops_at_the_limit():
    with pytest.raises(ProgrammesRuleBroken):
        check_max_bookings_per_session(MAX_BOOKINGS_PER_SESSION)


def test_max_programme_days_allows_the_whole_window():
    check_max_programme_days(build_programme(starts_on=START.isoformat(), ends_on=(START + timedelta(days=MAX_PROGRAMME_DAYS)).isoformat()))


def test_max_programme_days_refuses_a_day_more():
    with pytest.raises(ProgrammesRuleBroken):
        check_max_programme_days(build_programme(starts_on=START.isoformat(), ends_on=(START + timedelta(days=MAX_PROGRAMME_DAYS + 1)).isoformat()))


def test_max_programme_days_refuses_an_end_before_the_start():
    with pytest.raises(ProgrammesRuleBroken):
        check_max_programme_days(build_programme(starts_on=START.isoformat(), ends_on=(START - timedelta(days=1)).isoformat()))


@pytest.mark.parametrize("current, wanted", [
    ('booked', 'attended'),
    ('booked', 'cancelled'),
    ('booked', 'no_show'),
])
def test_programme_booking_allowed_moves(current, wanted):
    check_programme_booking_move(current, wanted)


@pytest.mark.parametrize("current, wanted", [
    ('booked', 'booked'),
    ('attended', 'booked'),
    ('attended', 'attended'),
    ('attended', 'cancelled'),
    ('attended', 'no_show'),
    ('cancelled', 'booked'),
    ('cancelled', 'attended'),
    ('cancelled', 'cancelled'),
    ('cancelled', 'no_show'),
    ('no_show', 'booked'),
    ('no_show', 'attended'),
    ('no_show', 'cancelled'),
    ('no_show', 'no_show'),
])
def test_programme_booking_refused_moves(current, wanted):
    with pytest.raises(ProgrammesRuleBroken):
        check_programme_booking_move(current, wanted)
