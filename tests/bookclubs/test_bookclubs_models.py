import pytest

from loans.bookclubs.errors import BookclubsInputError
from loans.bookclubs.models import BookClub, BookSet, SetBooking, ClubMeeting, SetDamageNote


def make_book_club(**changes):
    values = {'id': 'BOO-1', 'code': 'AB1', 'label': 'Value', 'branch_id': 'REF-1', 'meets_weekday': 1}
    values.update(changes)
    return BookClub(**values)


def test_book_club_takes_good_values():
    make_book_club().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('code', ''),
    ('code', 'AAAAAAAAA'),
    ('code', 'ab'),
    ('label', ''),
    ('label', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('branch_id', ''),
    ('branch_id', 'has space'),
    ('meets_weekday', -1),
    ('meets_weekday', 7),
])
def test_book_club_refuses_bad_values(field, value):
    with pytest.raises(BookclubsInputError):
        make_book_club(**{field: value}).check()


def test_book_club_row_round_trip():
    book_club = make_book_club()
    assert BookClub.from_row(book_club.as_row()) == book_club


def make_book_set(**changes):
    values = {'id': 'BOO-1', 'set_code': 'AB1', 'edition_id': 'REF-1', 'copies': 1}
    values.update(changes)
    return BookSet(**values)


def test_book_set_takes_good_values():
    make_book_set().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('set_code', ''),
    ('set_code', 'AAAAAAAAAAAAA'),
    ('set_code', 'ab'),
    ('edition_id', ''),
    ('edition_id', 'has space'),
    ('copies', 0),
    ('copies', 31),
])
def test_book_set_refuses_bad_values(field, value):
    with pytest.raises(BookclubsInputError):
        make_book_set(**{field: value}).check()


def test_book_set_row_round_trip():
    book_set = make_book_set()
    assert BookSet.from_row(book_set.as_row()) == book_set


def make_set_booking(**changes):
    values = {'id': 'SET-1', 'book_set_id': 'REF-1', 'book_club_id': 'REF-1', 'starts_on': '2026-01-05', 'ends_on': '2026-01-05', 'status': 'requested'}
    values.update(changes)
    return SetBooking(**values)


def test_set_booking_takes_good_values():
    make_set_booking().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('book_set_id', ''),
    ('book_set_id', 'has space'),
    ('book_club_id', ''),
    ('book_club_id', 'has space'),
    ('starts_on', '2026-13-01'),
    ('starts_on', ''),
    ('ends_on', '2026-13-01'),
    ('ends_on', ''),
    ('status', 'unknown'),
])
def test_set_booking_refuses_bad_values(field, value):
    with pytest.raises(BookclubsInputError):
        make_set_booking(**{field: value}).check()


def test_set_booking_row_round_trip():
    set_booking = make_set_booking()
    assert SetBooking.from_row(set_booking.as_row()) == set_booking


def make_club_meeting(**changes):
    values = {'id': 'CLU-1', 'book_club_id': 'REF-1', 'met_on': '2026-01-05', 'attendees': 1}
    values.update(changes)
    return ClubMeeting(**values)


def test_club_meeting_takes_good_values():
    make_club_meeting().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('book_club_id', ''),
    ('book_club_id', 'has space'),
    ('met_on', '2026-13-01'),
    ('met_on', ''),
    ('attendees', -1),
    ('attendees', 61),
])
def test_club_meeting_refuses_bad_values(field, value):
    with pytest.raises(BookclubsInputError):
        make_club_meeting(**{field: value}).check()


def test_club_meeting_row_round_trip():
    club_meeting = make_club_meeting()
    assert ClubMeeting.from_row(club_meeting.as_row()) == club_meeting


def make_set_damage_note(**changes):
    values = {'id': 'SET-1', 'book_set_id': 'REF-1', 'noted_on': '2026-01-05', 'copies_affected': 1}
    values.update(changes)
    return SetDamageNote(**values)


def test_set_damage_note_takes_good_values():
    make_set_damage_note().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('book_set_id', ''),
    ('book_set_id', 'has space'),
    ('noted_on', '2026-13-01'),
    ('noted_on', ''),
    ('copies_affected', 0),
    ('copies_affected', 31),
])
def test_set_damage_note_refuses_bad_values(field, value):
    with pytest.raises(BookclubsInputError):
        make_set_damage_note(**{field: value}).check()


def test_set_damage_note_row_round_trip():
    set_damage_note = make_set_damage_note()
    assert SetDamageNote.from_row(set_damage_note.as_row()) == set_damage_note
