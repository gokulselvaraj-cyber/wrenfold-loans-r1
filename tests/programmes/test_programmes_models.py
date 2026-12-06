import pytest

from loans.programmes.errors import ProgrammesInputError
from loans.programmes.models import Venue, Programme, ProgrammeSession, ProgrammeBooking, SessionFeedback


def make_venue(**changes):
    values = {'id': 'VEN-1', 'branch_id': 'REF-1', 'label': 'Value', 'seats': 1}
    values.update(changes)
    return Venue(**values)


def test_venue_takes_good_values():
    make_venue().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('branch_id', ''),
    ('branch_id', 'has space'),
    ('label', ''),
    ('label', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('seats', 0),
    ('seats', 401),
])
def test_venue_refuses_bad_values(field, value):
    with pytest.raises(ProgrammesInputError):
        make_venue(**{field: value}).check()


def test_venue_row_round_trip():
    venue = make_venue()
    assert Venue.from_row(venue.as_row()) == venue


def make_programme(**changes):
    values = {'id': 'PRO-1', 'title': 'Value', 'audience_code': 'AB1', 'branch_id': 'REF-1', 'starts_on': '2026-01-05', 'ends_on': '2026-01-05'}
    values.update(changes)
    return Programme(**values)


def test_programme_takes_good_values():
    make_programme().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('title', ''),
    ('title', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('audience_code', ''),
    ('audience_code', 'AAAAAAAAA'),
    ('audience_code', 'ab'),
    ('branch_id', ''),
    ('branch_id', 'has space'),
    ('starts_on', '2026-13-01'),
    ('starts_on', ''),
    ('ends_on', '2026-13-01'),
    ('ends_on', ''),
])
def test_programme_refuses_bad_values(field, value):
    with pytest.raises(ProgrammesInputError):
        make_programme(**{field: value}).check()


def test_programme_row_round_trip():
    programme = make_programme()
    assert Programme.from_row(programme.as_row()) == programme


def make_programme_session(**changes):
    values = {'id': 'PRO-1', 'programme_id': 'REF-1', 'venue_id': 'REF-1', 'held_on': '2026-01-05', 'starts_at': '09:30', 'capacity': 1}
    values.update(changes)
    return ProgrammeSession(**values)


def test_programme_session_takes_good_values():
    make_programme_session().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('programme_id', ''),
    ('programme_id', 'has space'),
    ('venue_id', ''),
    ('venue_id', 'has space'),
    ('held_on', '2026-13-01'),
    ('held_on', ''),
    ('starts_at', '25:00'),
    ('starts_at', '9.30'),
    ('capacity', 0),
    ('capacity', 401),
])
def test_programme_session_refuses_bad_values(field, value):
    with pytest.raises(ProgrammesInputError):
        make_programme_session(**{field: value}).check()


def test_programme_session_row_round_trip():
    programme_session = make_programme_session()
    assert ProgrammeSession.from_row(programme_session.as_row()) == programme_session


def make_programme_booking(**changes):
    values = {'id': 'PRO-1', 'programme_session_id': 'REF-1', 'member_id': 'AB1', 'booked_on': '2026-01-05', 'status': 'booked'}
    values.update(changes)
    return ProgrammeBooking(**values)


def test_programme_booking_takes_good_values():
    make_programme_booking().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('programme_session_id', ''),
    ('programme_session_id', 'has space'),
    ('member_id', ''),
    ('member_id', 'AAAAAAAAAAAAA'),
    ('member_id', 'ab'),
    ('booked_on', '2026-13-01'),
    ('booked_on', ''),
    ('status', 'unknown'),
])
def test_programme_booking_refuses_bad_values(field, value):
    with pytest.raises(ProgrammesInputError):
        make_programme_booking(**{field: value}).check()


def test_programme_booking_row_round_trip():
    programme_booking = make_programme_booking()
    assert ProgrammeBooking.from_row(programme_booking.as_row()) == programme_booking


def make_session_feedback(**changes):
    values = {'id': 'SES-1', 'programme_session_id': 'REF-1', 'score': 1, 'comment_code': None}
    values.update(changes)
    return SessionFeedback(**values)


def test_session_feedback_takes_good_values():
    make_session_feedback().check()


def test_session_feedback_takes_a_filled_comment_code():
    make_session_feedback(comment_code='AB1').check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('programme_session_id', ''),
    ('programme_session_id', 'has space'),
    ('score', 0),
    ('score', 6),
    ('comment_code', ''),
    ('comment_code', 'AAAAAAAAAAAAA'),
    ('comment_code', 'ab'),
])
def test_session_feedback_refuses_bad_values(field, value):
    with pytest.raises(ProgrammesInputError):
        make_session_feedback(**{field: value}).check()


def test_session_feedback_row_round_trip():
    session_feedback = make_session_feedback()
    assert SessionFeedback.from_row(session_feedback.as_row()) == session_feedback
