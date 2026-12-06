"""Records of catalogue: subjects, works, series, editions, copies."""
import re
from dataclasses import dataclass
from datetime import date

from loans.catalogue.errors import CatalogueInputError

_ID = re.compile(r"[A-Za-z0-9-]{1,24}")
_CODE = re.compile(r"[A-Z0-9-]+")
_TIME = re.compile(r"([01][0-9]|2[0-3]):[0-5][0-9]")

COPY_STATES = ('on_shelf', 'on_loan', 'in_transit', 'missing', 'withdrawn',)


def _catalogue_date_ok(value: object) -> bool:
    if not isinstance(value, str) or len(value) != 10:
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


@dataclass
class Subject:
    """One row of catalogue_subjects."""

    id: str
    code: str
    label: str
    parent_id: str | None = None

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise CatalogueInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.code, str) or not 1 <= len(self.code) <= 8 or not _CODE.fullmatch(self.code):
            raise CatalogueInputError("code", "must be 1 to 8 capital letters, digits or dashes")
        if not isinstance(self.label, str) or not 1 <= len(self.label) <= 80:
            raise CatalogueInputError("label", "must be 1 to 80 characters")
        if self.parent_id is not None:
            if not isinstance(self.parent_id, str) or not _ID.fullmatch(self.parent_id):
                raise CatalogueInputError("parent_id", "must be the id of a subject")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.code, self.label, self.parent_id,)

    @classmethod
    def from_row(cls, row: tuple) -> "Subject":
        """A record read back from the table."""
        return cls(id=row[0], code=row[1], label=row[2], parent_id=row[3])


@dataclass
class Work:
    """One row of catalogue_works."""

    id: str
    title: str
    author_name: str
    subject_id: str
    first_published: int
    language_code: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise CatalogueInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.title, str) or not 1 <= len(self.title) <= 200:
            raise CatalogueInputError("title", "must be 1 to 200 characters")
        if not isinstance(self.author_name, str) or not 1 <= len(self.author_name) <= 120:
            raise CatalogueInputError("author_name", "must be 1 to 120 characters")
        if not isinstance(self.subject_id, str) or not _ID.fullmatch(self.subject_id):
            raise CatalogueInputError("subject_id", "must be the id of a subject")
        if not isinstance(self.first_published, int) or isinstance(self.first_published, bool) or not 1450 <= self.first_published <= 2100:
            raise CatalogueInputError("first_published", "must be a whole number from 1450 to 2100")
        if not isinstance(self.language_code, str) or not 1 <= len(self.language_code) <= 3 or not _CODE.fullmatch(self.language_code):
            raise CatalogueInputError("language_code", "must be 1 to 3 capital letters, digits or dashes")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.title, self.author_name, self.subject_id, self.first_published, self.language_code,)

    @classmethod
    def from_row(cls, row: tuple) -> "Work":
        """A record read back from the table."""
        return cls(id=row[0], title=row[1], author_name=row[2], subject_id=row[3], first_published=row[4], language_code=row[5])


@dataclass
class Series:
    """One row of catalogue_series."""

    id: str
    name: str
    publisher: str
    planned_volumes: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise CatalogueInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.name, str) or not 1 <= len(self.name) <= 120:
            raise CatalogueInputError("name", "must be 1 to 120 characters")
        if not isinstance(self.publisher, str) or not 1 <= len(self.publisher) <= 120:
            raise CatalogueInputError("publisher", "must be 1 to 120 characters")
        if not isinstance(self.planned_volumes, int) or isinstance(self.planned_volumes, bool) or not 1 <= self.planned_volumes <= 200:
            raise CatalogueInputError("planned_volumes", "must be a whole number from 1 to 200")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.name, self.publisher, self.planned_volumes,)

    @classmethod
    def from_row(cls, row: tuple) -> "Series":
        """A record read back from the table."""
        return cls(id=row[0], name=row[1], publisher=row[2], planned_volumes=row[3])


@dataclass
class Edition:
    """One row of catalogue_editions."""

    id: str
    work_id: str
    publisher: str
    published_year: int
    format_code: str
    page_count: int
    series_id: str | None = None

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise CatalogueInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.work_id, str) or not _ID.fullmatch(self.work_id):
            raise CatalogueInputError("work_id", "must be the id of a work")
        if not isinstance(self.publisher, str) or not 1 <= len(self.publisher) <= 120:
            raise CatalogueInputError("publisher", "must be 1 to 120 characters")
        if not isinstance(self.published_year, int) or isinstance(self.published_year, bool) or not 1450 <= self.published_year <= 2100:
            raise CatalogueInputError("published_year", "must be a whole number from 1450 to 2100")
        if not isinstance(self.format_code, str) or not 1 <= len(self.format_code) <= 6 or not _CODE.fullmatch(self.format_code):
            raise CatalogueInputError("format_code", "must be 1 to 6 capital letters, digits or dashes")
        if not isinstance(self.page_count, int) or isinstance(self.page_count, bool) or not 1 <= self.page_count <= 5000:
            raise CatalogueInputError("page_count", "must be a whole number from 1 to 5000")
        if self.series_id is not None:
            if not isinstance(self.series_id, str) or not _ID.fullmatch(self.series_id):
                raise CatalogueInputError("series_id", "must be the id of a series")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.work_id, self.publisher, self.published_year, self.format_code, self.page_count, self.series_id,)

    @classmethod
    def from_row(cls, row: tuple) -> "Edition":
        """A record read back from the table."""
        return cls(id=row[0], work_id=row[1], publisher=row[2], published_year=row[3], format_code=row[4], page_count=row[5], series_id=row[6])


@dataclass
class Copy:
    """One row of catalogue_copies."""

    id: str
    edition_id: str
    branch_code: str
    shelf_mark: str
    acquired_on: str
    status: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise CatalogueInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.edition_id, str) or not _ID.fullmatch(self.edition_id):
            raise CatalogueInputError("edition_id", "must be the id of a edition")
        if not isinstance(self.branch_code, str) or not 1 <= len(self.branch_code) <= 8 or not _CODE.fullmatch(self.branch_code):
            raise CatalogueInputError("branch_code", "must be 1 to 8 capital letters, digits or dashes")
        if not isinstance(self.shelf_mark, str) or not 1 <= len(self.shelf_mark) <= 24:
            raise CatalogueInputError("shelf_mark", "must be 1 to 24 characters")
        if not _catalogue_date_ok(self.acquired_on):
            raise CatalogueInputError("acquired_on", "must be a date written YYYY-MM-DD")
        if self.status not in COPY_STATES:
            raise CatalogueInputError("status", "must be one of " + ", ".join(COPY_STATES))

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.edition_id, self.branch_code, self.shelf_mark, self.acquired_on, self.status,)

    @classmethod
    def from_row(cls, row: tuple) -> "Copy":
        """A record read back from the table."""
        return cls(id=row[0], edition_id=row[1], branch_code=row[2], shelf_mark=row[3], acquired_on=row[4], status=row[5])
