"""Records of local studies: archive collections, archive boxes, archive items, reading room requests, digitisation jobs."""
import re
from dataclasses import dataclass
from datetime import date

from loans.localstudies.errors import LocalstudiesInputError

_ID = re.compile(r"[A-Za-z0-9-]{1,24}")
_CODE = re.compile(r"[A-Z0-9-]+")
_TIME = re.compile(r"([01][0-9]|2[0-3]):[0-5][0-9]")

READING_ROOM_REQUEST_STATES = ('requested', 'fetched', 'returned_to_store', 'refused',)
DIGITISATION_JOB_STATES = ('queued', 'scanning', 'done',)


def _localstudies_date_ok(value: object) -> bool:
    if not isinstance(value, str) or len(value) != 10:
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


@dataclass
class ArchiveCollection:
    """One row of localstudies_archive_collections."""

    id: str
    code: str
    title: str
    date_range: str
    access_code: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise LocalstudiesInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.code, str) or not 1 <= len(self.code) <= 12 or not _CODE.fullmatch(self.code):
            raise LocalstudiesInputError("code", "must be 1 to 12 capital letters, digits or dashes")
        if not isinstance(self.title, str) or not 1 <= len(self.title) <= 200:
            raise LocalstudiesInputError("title", "must be 1 to 200 characters")
        if not isinstance(self.date_range, str) or not 1 <= len(self.date_range) <= 40:
            raise LocalstudiesInputError("date_range", "must be 1 to 40 characters")
        if not isinstance(self.access_code, str) or not 1 <= len(self.access_code) <= 8 or not _CODE.fullmatch(self.access_code):
            raise LocalstudiesInputError("access_code", "must be 1 to 8 capital letters, digits or dashes")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.code, self.title, self.date_range, self.access_code,)

    @classmethod
    def from_row(cls, row: tuple) -> "ArchiveCollection":
        """A record read back from the table."""
        return cls(id=row[0], code=row[1], title=row[2], date_range=row[3], access_code=row[4])


@dataclass
class ArchiveBox:
    """One row of localstudies_archive_boxes."""

    id: str
    archive_collection_id: str
    box_label: str
    store_location: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise LocalstudiesInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.archive_collection_id, str) or not _ID.fullmatch(self.archive_collection_id):
            raise LocalstudiesInputError("archive_collection_id", "must be the id of a archive collection")
        if not isinstance(self.box_label, str) or not 1 <= len(self.box_label) <= 16 or not _CODE.fullmatch(self.box_label):
            raise LocalstudiesInputError("box_label", "must be 1 to 16 capital letters, digits or dashes")
        if not isinstance(self.store_location, str) or not 1 <= len(self.store_location) <= 40:
            raise LocalstudiesInputError("store_location", "must be 1 to 40 characters")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.archive_collection_id, self.box_label, self.store_location,)

    @classmethod
    def from_row(cls, row: tuple) -> "ArchiveBox":
        """A record read back from the table."""
        return cls(id=row[0], archive_collection_id=row[1], box_label=row[2], store_location=row[3])


@dataclass
class ArchiveItem:
    """One row of localstudies_archive_items."""

    id: str
    archive_box_id: str
    item_label: str
    description: str
    fragile: bool

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise LocalstudiesInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.archive_box_id, str) or not _ID.fullmatch(self.archive_box_id):
            raise LocalstudiesInputError("archive_box_id", "must be the id of a archive box")
        if not isinstance(self.item_label, str) or not 1 <= len(self.item_label) <= 20 or not _CODE.fullmatch(self.item_label):
            raise LocalstudiesInputError("item_label", "must be 1 to 20 capital letters, digits or dashes")
        if not isinstance(self.description, str) or not 1 <= len(self.description) <= 200:
            raise LocalstudiesInputError("description", "must be 1 to 200 characters")
        if not isinstance(self.fragile, bool):
            raise LocalstudiesInputError("fragile", "must be true or false")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.archive_box_id, self.item_label, self.description, self.fragile,)

    @classmethod
    def from_row(cls, row: tuple) -> "ArchiveItem":
        """A record read back from the table."""
        return cls(id=row[0], archive_box_id=row[1], item_label=row[2], description=row[3], fragile=row[4])


@dataclass
class ReadingRoomRequest:
    """One row of localstudies_reading_room_requests."""

    id: str
    archive_item_id: str
    member_id: str
    requested_for: str
    status: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise LocalstudiesInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.archive_item_id, str) or not _ID.fullmatch(self.archive_item_id):
            raise LocalstudiesInputError("archive_item_id", "must be the id of a archive item")
        if not isinstance(self.member_id, str) or not 1 <= len(self.member_id) <= 12 or not _CODE.fullmatch(self.member_id):
            raise LocalstudiesInputError("member_id", "must be 1 to 12 capital letters, digits or dashes")
        if not _localstudies_date_ok(self.requested_for):
            raise LocalstudiesInputError("requested_for", "must be a date written YYYY-MM-DD")
        if self.status not in READING_ROOM_REQUEST_STATES:
            raise LocalstudiesInputError("status", "must be one of " + ", ".join(READING_ROOM_REQUEST_STATES))

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.archive_item_id, self.member_id, self.requested_for, self.status,)

    @classmethod
    def from_row(cls, row: tuple) -> "ReadingRoomRequest":
        """A record read back from the table."""
        return cls(id=row[0], archive_item_id=row[1], member_id=row[2], requested_for=row[3], status=row[4])


@dataclass
class DigitisationJob:
    """One row of localstudies_digitisation_jobs."""

    id: str
    archive_item_id: str
    requested_on: str
    pages: int
    status: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise LocalstudiesInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.archive_item_id, str) or not _ID.fullmatch(self.archive_item_id):
            raise LocalstudiesInputError("archive_item_id", "must be the id of a archive item")
        if not _localstudies_date_ok(self.requested_on):
            raise LocalstudiesInputError("requested_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.pages, int) or isinstance(self.pages, bool) or not 1 <= self.pages <= 2000:
            raise LocalstudiesInputError("pages", "must be a whole number from 1 to 2000")
        if self.status not in DIGITISATION_JOB_STATES:
            raise LocalstudiesInputError("status", "must be one of " + ", ".join(DIGITISATION_JOB_STATES))

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.archive_item_id, self.requested_on, self.pages, self.status,)

    @classmethod
    def from_row(cls, row: tuple) -> "DigitisationJob":
        """A record read back from the table."""
        return cls(id=row[0], archive_item_id=row[1], requested_on=row[2], pages=row[3], status=row[4])
