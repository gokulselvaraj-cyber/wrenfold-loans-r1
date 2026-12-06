"""HTTP endpoints of book clubs, mounted under /bookclubs by loans/app.py."""
from dataclasses import asdict

from fastapi import APIRouter, HTTPException

from loans.bookclubs.desk import BookclubsDesk
from loans.bookclubs.errors import BookclubsInputError, BookclubsNotFound, BookclubsRuleBroken
from loans.bookclubs.models import BookClub, BookSet, SetBooking, ClubMeeting, SetDamageNote

router = APIRouter()
desk = BookclubsDesk()


@router.post("/book-clubs", status_code=201)
def create_book_club(body: dict) -> dict:
    """Add a book club from the fields in the request body."""
    try:
        book_club = desk.add_book_club(BookClub(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (BookclubsInputError, BookclubsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except BookclubsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(book_club)


@router.get("/book-clubs/{book_club_id}")
def read_book_club(book_club_id: str) -> dict:
    """One book club by id."""
    try:
        return asdict(desk.find_book_club(book_club_id))
    except BookclubsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/book-clubs")
def browse_book_clubs(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of book clubs."""
    return [asdict(x) for x in desk.list_book_clubs(min(limit, 500), max(offset, 0))]


@router.get("/book-clubs/by-branch-id/{value}")
def book_clubs_by_branch_id(value: str) -> list[dict]:
    """The book clubs that point at one branch."""
    return [asdict(x) for x in desk.book_clubs_for_branch_id(value)]


@router.delete("/book-clubs/{book_club_id}", status_code=204)
def delete_book_club(book_club_id: str) -> None:
    """Delete a book club."""
    try:
        desk.remove_book_club(book_club_id)
    except BookclubsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/book-sets", status_code=201)
def create_book_set(body: dict) -> dict:
    """Add a book set from the fields in the request body."""
    try:
        book_set = desk.add_book_set(BookSet(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (BookclubsInputError, BookclubsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except BookclubsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(book_set)


@router.get("/book-sets/{book_set_id}")
def read_book_set(book_set_id: str) -> dict:
    """One book set by id."""
    try:
        return asdict(desk.find_book_set(book_set_id))
    except BookclubsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/book-sets")
def browse_book_sets(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of book sets."""
    return [asdict(x) for x in desk.list_book_sets(min(limit, 500), max(offset, 0))]


@router.get("/book-sets/by-edition-id/{value}")
def book_sets_by_edition_id(value: str) -> list[dict]:
    """The book sets that point at one edition."""
    return [asdict(x) for x in desk.book_sets_for_edition_id(value)]


@router.delete("/book-sets/{book_set_id}", status_code=204)
def delete_book_set(book_set_id: str) -> None:
    """Delete a book set."""
    try:
        desk.remove_book_set(book_set_id)
    except BookclubsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/set-bookings", status_code=201)
def create_set_booking(body: dict) -> dict:
    """Add a set booking from the fields in the request body."""
    try:
        set_booking = desk.add_set_booking(SetBooking(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (BookclubsInputError, BookclubsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except BookclubsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(set_booking)


@router.get("/set-bookings/{set_booking_id}")
def read_set_booking(set_booking_id: str) -> dict:
    """One set booking by id."""
    try:
        return asdict(desk.find_set_booking(set_booking_id))
    except BookclubsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/set-bookings")
def browse_set_bookings(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of set bookings."""
    return [asdict(x) for x in desk.list_set_bookings(min(limit, 500), max(offset, 0))]


@router.get("/set-bookings/by-book-set-id/{value}")
def set_bookings_by_book_set_id(value: str) -> list[dict]:
    """The set bookings that point at one book set."""
    return [asdict(x) for x in desk.set_bookings_for_book_set_id(value)]


@router.get("/set-bookings/by-book-club-id/{value}")
def set_bookings_by_book_club_id(value: str) -> list[dict]:
    """The set bookings that point at one book club."""
    return [asdict(x) for x in desk.set_bookings_for_book_club_id(value)]


@router.post("/set-bookings/{set_booking_id}/status")
def change_set_booking_status(set_booking_id: str, to: str) -> dict:
    """Move a set booking to another status."""
    try:
        return asdict(desk.move_set_booking(set_booking_id, to))
    except BookclubsRuleBroken as err:
        raise HTTPException(status_code=409, detail=str(err)) from err
    except BookclubsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/club-meetings", status_code=201)
def create_club_meeting(body: dict) -> dict:
    """Add a club meeting from the fields in the request body."""
    try:
        club_meeting = desk.add_club_meeting(ClubMeeting(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (BookclubsInputError, BookclubsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except BookclubsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(club_meeting)


@router.get("/club-meetings/{club_meeting_id}")
def read_club_meeting(club_meeting_id: str) -> dict:
    """One club meeting by id."""
    try:
        return asdict(desk.find_club_meeting(club_meeting_id))
    except BookclubsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/club-meetings")
def browse_club_meetings(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of club meetings."""
    return [asdict(x) for x in desk.list_club_meetings(min(limit, 500), max(offset, 0))]


@router.get("/club-meetings/by-book-club-id/{value}")
def club_meetings_by_book_club_id(value: str) -> list[dict]:
    """The club meetings that point at one book club."""
    return [asdict(x) for x in desk.club_meetings_for_book_club_id(value)]


@router.delete("/club-meetings/{club_meeting_id}", status_code=204)
def delete_club_meeting(club_meeting_id: str) -> None:
    """Delete a club meeting."""
    try:
        desk.remove_club_meeting(club_meeting_id)
    except BookclubsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/set-damage-notes", status_code=201)
def create_set_damage_note(body: dict) -> dict:
    """Add a set damage note from the fields in the request body."""
    try:
        set_damage_note = desk.add_set_damage_note(SetDamageNote(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (BookclubsInputError, BookclubsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except BookclubsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(set_damage_note)


@router.get("/set-damage-notes/{set_damage_note_id}")
def read_set_damage_note(set_damage_note_id: str) -> dict:
    """One set damage note by id."""
    try:
        return asdict(desk.find_set_damage_note(set_damage_note_id))
    except BookclubsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/set-damage-notes")
def browse_set_damage_notes(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of set damage notes."""
    return [asdict(x) for x in desk.list_set_damage_notes(min(limit, 500), max(offset, 0))]


@router.get("/set-damage-notes/by-book-set-id/{value}")
def set_damage_notes_by_book_set_id(value: str) -> list[dict]:
    """The set damage notes that point at one book set."""
    return [asdict(x) for x in desk.set_damage_notes_for_book_set_id(value)]


@router.delete("/set-damage-notes/{set_damage_note_id}", status_code=204)
def delete_set_damage_note(set_damage_note_id: str) -> None:
    """Delete a set damage note."""
    try:
        desk.remove_set_damage_note(set_damage_note_id)
    except BookclubsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
