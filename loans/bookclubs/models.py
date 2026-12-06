"""Records of book clubs: book clubs, book sets, set bookings, club meetings, set damage notes."""
import re
from dataclasses import dataclass
from datetime import date

from loans.bookclubs.errors import BookclubsInputError

_ID = re.compile(r"[A-Za-z0-9-]{1,24}")
_CODE = re.compile(r"[A-Z0-9-]+")
_TIME = re.compile(r"([01][0-9]|2[0-3]):[0-5][0-9]")

SET_BOOKING_STATES = ('requested', 'out', 'back', 'cancelled',)


def _bookclubs_date_ok(value: object) -> bool:
    if not isinstance(value, str) or len(value) != 10:
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


@dataclass
class BookClub:
    """One row of bookclubs_book_clubs."""

    id: str
    code: str
    label: str
    branch_id: str
    meets_weekday: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise BookclubsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.code, str) or not 1 <= len(self.code) <= 8 or not _CODE.fullmatch(self.code):
            raise BookclubsInputError("code", "must be 1 to 8 capital letters, digits or dashes")
        if not isinstance(self.label, str) or not 1 <= len(self.label) <= 80:
            raise BookclubsInputError("label", "must be 1 to 80 characters")
        if not isinstance(self.branch_id, str) or not _ID.fullmatch(self.branch_id):
            raise BookclubsInputError("branch_id", "must be the id of a branch")
        if not isinstance(self.meets_weekday, int) or isinstance(self.meets_weekday, bool) or not 0 <= self.meets_weekday <= 6:
            raise BookclubsInputError("meets_weekday", "must be a whole number from 0 to 6")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.code, self.label, self.branch_id, self.meets_weekday,)

    @classmethod
    def from_row(cls, row: tuple) -> "BookClub":
        """A record read back from the table."""
        return cls(id=row[0], code=row[1], label=row[2], branch_id=row[3], meets_weekday=row[4])


@dataclass
class BookSet:
    """One row of bookclubs_book_sets."""

    id: str
    set_code: str
    edition_id: str
    copies: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise BookclubsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.set_code, str) or not 1 <= len(self.set_code) <= 12 or not _CODE.fullmatch(self.set_code):
            raise BookclubsInputError("set_code", "must be 1 to 12 capital letters, digits or dashes")
        if not isinstance(self.edition_id, str) or not _ID.fullmatch(self.edition_id):
            raise BookclubsInputError("edition_id", "must be the id of a edition")
        if not isinstance(self.copies, int) or isinstance(self.copies, bool) or not 1 <= self.copies <= 30:
            raise BookclubsInputError("copies", "must be a whole number from 1 to 30")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.set_code, self.edition_id, self.copies,)

    @classmethod
    def from_row(cls, row: tuple) -> "BookSet":
        """A record read back from the table."""
        return cls(id=row[0], set_code=row[1], edition_id=row[2], copies=row[3])


@dataclass
class SetBooking:
    """One row of bookclubs_set_bookings."""

    id: str
    book_set_id: str
    book_club_id: str
    starts_on: str
    ends_on: str
    status: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise BookclubsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.book_set_id, str) or not _ID.fullmatch(self.book_set_id):
            raise BookclubsInputError("book_set_id", "must be the id of a book set")
        if not isinstance(self.book_club_id, str) or not _ID.fullmatch(self.book_club_id):
            raise BookclubsInputError("book_club_id", "must be the id of a book club")
        if not _bookclubs_date_ok(self.starts_on):
            raise BookclubsInputError("starts_on", "must be a date written YYYY-MM-DD")
        if not _bookclubs_date_ok(self.ends_on):
            raise BookclubsInputError("ends_on", "must be a date written YYYY-MM-DD")
        if self.status not in SET_BOOKING_STATES:
            raise BookclubsInputError("status", "must be one of " + ", ".join(SET_BOOKING_STATES))

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.book_set_id, self.book_club_id, self.starts_on, self.ends_on, self.status,)

    @classmethod
    def from_row(cls, row: tuple) -> "SetBooking":
        """A record read back from the table."""
        return cls(id=row[0], book_set_id=row[1], book_club_id=row[2], starts_on=row[3], ends_on=row[4], status=row[5])


@dataclass
class ClubMeeting:
    """One row of bookclubs_club_meetings."""

    id: str
    book_club_id: str
    met_on: str
    attendees: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise BookclubsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.book_club_id, str) or not _ID.fullmatch(self.book_club_id):
            raise BookclubsInputError("book_club_id", "must be the id of a book club")
        if not _bookclubs_date_ok(self.met_on):
            raise BookclubsInputError("met_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.attendees, int) or isinstance(self.attendees, bool) or not 0 <= self.attendees <= 60:
            raise BookclubsInputError("attendees", "must be a whole number from 0 to 60")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.book_club_id, self.met_on, self.attendees,)

    @classmethod
    def from_row(cls, row: tuple) -> "ClubMeeting":
        """A record read back from the table."""
        return cls(id=row[0], book_club_id=row[1], met_on=row[2], attendees=row[3])


@dataclass
class SetDamageNote:
    """One row of bookclubs_set_damage_notes."""

    id: str
    book_set_id: str
    noted_on: str
    copies_affected: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise BookclubsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.book_set_id, str) or not _ID.fullmatch(self.book_set_id):
            raise BookclubsInputError("book_set_id", "must be the id of a book set")
        if not _bookclubs_date_ok(self.noted_on):
            raise BookclubsInputError("noted_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.copies_affected, int) or isinstance(self.copies_affected, bool) or not 1 <= self.copies_affected <= 30:
            raise BookclubsInputError("copies_affected", "must be a whole number from 1 to 30")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.book_set_id, self.noted_on, self.copies_affected,)

    @classmethod
    def from_row(cls, row: tuple) -> "SetDamageNote":
        """A record read back from the table."""
        return cls(id=row[0], book_set_id=row[1], noted_on=row[2], copies_affected=row[3])
