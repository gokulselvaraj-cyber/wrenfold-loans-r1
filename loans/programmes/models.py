"""Records of programmes: venues, programmes, programme sessions, programme bookings, session feedback."""
import re
from dataclasses import dataclass
from datetime import date

from loans.programmes.errors import ProgrammesInputError

_ID = re.compile(r"[A-Za-z0-9-]{1,24}")
_CODE = re.compile(r"[A-Z0-9-]+")
_TIME = re.compile(r"([01][0-9]|2[0-3]):[0-5][0-9]")

PROGRAMME_BOOKING_STATES = ('booked', 'attended', 'cancelled', 'no_show',)


def _programmes_date_ok(value: object) -> bool:
    if not isinstance(value, str) or len(value) != 10:
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


@dataclass
class Venue:
    """One row of programmes_venues."""

    id: str
    branch_id: str
    label: str
    seats: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise ProgrammesInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.branch_id, str) or not _ID.fullmatch(self.branch_id):
            raise ProgrammesInputError("branch_id", "must be the id of a branch")
        if not isinstance(self.label, str) or not 1 <= len(self.label) <= 60:
            raise ProgrammesInputError("label", "must be 1 to 60 characters")
        if not isinstance(self.seats, int) or isinstance(self.seats, bool) or not 1 <= self.seats <= 400:
            raise ProgrammesInputError("seats", "must be a whole number from 1 to 400")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.branch_id, self.label, self.seats,)

    @classmethod
    def from_row(cls, row: tuple) -> "Venue":
        """A record read back from the table."""
        return cls(id=row[0], branch_id=row[1], label=row[2], seats=row[3])


@dataclass
class Programme:
    """One row of programmes_programmes."""

    id: str
    title: str
    audience_code: str
    branch_id: str
    starts_on: str
    ends_on: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise ProgrammesInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.title, str) or not 1 <= len(self.title) <= 120:
            raise ProgrammesInputError("title", "must be 1 to 120 characters")
        if not isinstance(self.audience_code, str) or not 1 <= len(self.audience_code) <= 8 or not _CODE.fullmatch(self.audience_code):
            raise ProgrammesInputError("audience_code", "must be 1 to 8 capital letters, digits or dashes")
        if not isinstance(self.branch_id, str) or not _ID.fullmatch(self.branch_id):
            raise ProgrammesInputError("branch_id", "must be the id of a branch")
        if not _programmes_date_ok(self.starts_on):
            raise ProgrammesInputError("starts_on", "must be a date written YYYY-MM-DD")
        if not _programmes_date_ok(self.ends_on):
            raise ProgrammesInputError("ends_on", "must be a date written YYYY-MM-DD")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.title, self.audience_code, self.branch_id, self.starts_on, self.ends_on,)

    @classmethod
    def from_row(cls, row: tuple) -> "Programme":
        """A record read back from the table."""
        return cls(id=row[0], title=row[1], audience_code=row[2], branch_id=row[3], starts_on=row[4], ends_on=row[5])


@dataclass
class ProgrammeSession:
    """One row of programmes_programme_sessions."""

    id: str
    programme_id: str
    venue_id: str
    held_on: str
    starts_at: str
    capacity: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise ProgrammesInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.programme_id, str) or not _ID.fullmatch(self.programme_id):
            raise ProgrammesInputError("programme_id", "must be the id of a programme")
        if not isinstance(self.venue_id, str) or not _ID.fullmatch(self.venue_id):
            raise ProgrammesInputError("venue_id", "must be the id of a venue")
        if not _programmes_date_ok(self.held_on):
            raise ProgrammesInputError("held_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.starts_at, str) or not _TIME.fullmatch(self.starts_at):
            raise ProgrammesInputError("starts_at", "must be a time written HH:MM")
        if not isinstance(self.capacity, int) or isinstance(self.capacity, bool) or not 1 <= self.capacity <= 400:
            raise ProgrammesInputError("capacity", "must be a whole number from 1 to 400")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.programme_id, self.venue_id, self.held_on, self.starts_at, self.capacity,)

    @classmethod
    def from_row(cls, row: tuple) -> "ProgrammeSession":
        """A record read back from the table."""
        return cls(id=row[0], programme_id=row[1], venue_id=row[2], held_on=row[3], starts_at=row[4], capacity=row[5])


@dataclass
class ProgrammeBooking:
    """One row of programmes_programme_bookings."""

    id: str
    programme_session_id: str
    member_id: str
    booked_on: str
    status: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise ProgrammesInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.programme_session_id, str) or not _ID.fullmatch(self.programme_session_id):
            raise ProgrammesInputError("programme_session_id", "must be the id of a programme session")
        if not isinstance(self.member_id, str) or not 1 <= len(self.member_id) <= 12 or not _CODE.fullmatch(self.member_id):
            raise ProgrammesInputError("member_id", "must be 1 to 12 capital letters, digits or dashes")
        if not _programmes_date_ok(self.booked_on):
            raise ProgrammesInputError("booked_on", "must be a date written YYYY-MM-DD")
        if self.status not in PROGRAMME_BOOKING_STATES:
            raise ProgrammesInputError("status", "must be one of " + ", ".join(PROGRAMME_BOOKING_STATES))

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.programme_session_id, self.member_id, self.booked_on, self.status,)

    @classmethod
    def from_row(cls, row: tuple) -> "ProgrammeBooking":
        """A record read back from the table."""
        return cls(id=row[0], programme_session_id=row[1], member_id=row[2], booked_on=row[3], status=row[4])


@dataclass
class SessionFeedback:
    """One row of programmes_session_feedback."""

    id: str
    programme_session_id: str
    score: int
    comment_code: str | None = None

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise ProgrammesInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.programme_session_id, str) or not _ID.fullmatch(self.programme_session_id):
            raise ProgrammesInputError("programme_session_id", "must be the id of a programme session")
        if not isinstance(self.score, int) or isinstance(self.score, bool) or not 1 <= self.score <= 5:
            raise ProgrammesInputError("score", "must be a whole number from 1 to 5")
        if self.comment_code is not None:
            if not isinstance(self.comment_code, str) or not 1 <= len(self.comment_code) <= 12 or not _CODE.fullmatch(self.comment_code):
                raise ProgrammesInputError("comment_code", "must be 1 to 12 capital letters, digits or dashes")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.programme_session_id, self.score, self.comment_code,)

    @classmethod
    def from_row(cls, row: tuple) -> "SessionFeedback":
        """A record read back from the table."""
        return cls(id=row[0], programme_session_id=row[1], score=row[2], comment_code=row[3])
