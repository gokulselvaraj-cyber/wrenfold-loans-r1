from datetime import date, timedelta

import pytest

from loans.bookclubs.errors import BookclubsRuleBroken
from loans.bookclubs.models import BookSet, SetBooking
from loans.bookclubs.rules import (
    MAX_COPIES_PER_BOOK_SET,
    MAX_SET_BOOKING_DAYS,
    check_max_copies_per_book_set,
    check_max_set_booking_days,
    check_set_booking_move,
)

START = date.fromisoformat('2026-01-05')


def build_book_set(**changes):
    values = {'id': 'BOO-9', 'set_code': 'AB1', 'edition_id': 'REF-1', 'copies': 1}
    values.update(changes)
    return BookSet(**values)


def build_set_booking(**changes):
    values = {'id': 'SET-9', 'book_set_id': 'REF-1', 'book_club_id': 'REF-1', 'starts_on': '2026-01-05', 'ends_on': '2026-01-05', 'status': 'requested'}
    values.update(changes)
    return SetBooking(**values)


def test_max_set_booking_days_allows_the_whole_window():
    check_max_set_booking_days(build_set_booking(starts_on=START.isoformat(), ends_on=(START + timedelta(days=MAX_SET_BOOKING_DAYS)).isoformat()))


def test_max_set_booking_days_refuses_a_day_more():
    with pytest.raises(BookclubsRuleBroken):
        check_max_set_booking_days(build_set_booking(starts_on=START.isoformat(), ends_on=(START + timedelta(days=MAX_SET_BOOKING_DAYS + 1)).isoformat()))


def test_max_set_booking_days_refuses_an_end_before_the_start():
    with pytest.raises(BookclubsRuleBroken):
        check_max_set_booking_days(build_set_booking(starts_on=START.isoformat(), ends_on=(START - timedelta(days=1)).isoformat()))


def test_max_copies_per_book_set_allows_the_value_itself():
    check_max_copies_per_book_set(build_book_set(copies=MAX_COPIES_PER_BOOK_SET))


def test_max_copies_per_book_set_refuses_one_past_it():
    with pytest.raises(BookclubsRuleBroken):
        check_max_copies_per_book_set(build_book_set(copies=MAX_COPIES_PER_BOOK_SET + 1))


@pytest.mark.parametrize("current, wanted", [
    ('requested', 'out'),
    ('requested', 'cancelled'),
    ('out', 'back'),
])
def test_set_booking_allowed_moves(current, wanted):
    check_set_booking_move(current, wanted)


@pytest.mark.parametrize("current, wanted", [
    ('requested', 'requested'),
    ('requested', 'back'),
    ('out', 'requested'),
    ('out', 'out'),
    ('out', 'cancelled'),
    ('back', 'requested'),
    ('back', 'out'),
    ('back', 'back'),
    ('back', 'cancelled'),
    ('cancelled', 'requested'),
    ('cancelled', 'out'),
    ('cancelled', 'back'),
    ('cancelled', 'cancelled'),
])
def test_set_booking_refused_moves(current, wanted):
    with pytest.raises(BookclubsRuleBroken):
        check_set_booking_move(current, wanted)
