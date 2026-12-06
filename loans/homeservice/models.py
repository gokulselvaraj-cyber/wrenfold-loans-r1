"""Records of home library service: home routes, home reader profiles, home visits, visit items, driver shifts."""
import re
from dataclasses import dataclass
from datetime import date

from loans.homeservice.errors import HomeserviceInputError

_ID = re.compile(r"[A-Za-z0-9-]{1,24}")
_CODE = re.compile(r"[A-Z0-9-]+")
_TIME = re.compile(r"([01][0-9]|2[0-3]):[0-5][0-9]")

HOME_VISIT_STATES = ('planned', 'made', 'missed',)


def _homeservice_date_ok(value: object) -> bool:
    if not isinstance(value, str) or len(value) != 10:
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


@dataclass
class HomeRoute:
    """One row of homeservice_home_routes."""

    id: str
    code: str
    label: str
    weekday: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise HomeserviceInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.code, str) or not 1 <= len(self.code) <= 8 or not _CODE.fullmatch(self.code):
            raise HomeserviceInputError("code", "must be 1 to 8 capital letters, digits or dashes")
        if not isinstance(self.label, str) or not 1 <= len(self.label) <= 80:
            raise HomeserviceInputError("label", "must be 1 to 80 characters")
        if not isinstance(self.weekday, int) or isinstance(self.weekday, bool) or not 0 <= self.weekday <= 6:
            raise HomeserviceInputError("weekday", "must be a whole number from 0 to 6")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.code, self.label, self.weekday,)

    @classmethod
    def from_row(cls, row: tuple) -> "HomeRoute":
        """A record read back from the table."""
        return cls(id=row[0], code=row[1], label=row[2], weekday=row[3])


@dataclass
class HomeReaderProfile:
    """One row of homeservice_home_reader_profiles."""

    id: str
    member_id: str
    home_route_id: str
    large_print: bool
    audio: bool
    items_per_visit: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise HomeserviceInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.member_id, str) or not 1 <= len(self.member_id) <= 12 or not _CODE.fullmatch(self.member_id):
            raise HomeserviceInputError("member_id", "must be 1 to 12 capital letters, digits or dashes")
        if not isinstance(self.home_route_id, str) or not _ID.fullmatch(self.home_route_id):
            raise HomeserviceInputError("home_route_id", "must be the id of a home route")
        if not isinstance(self.large_print, bool):
            raise HomeserviceInputError("large_print", "must be true or false")
        if not isinstance(self.audio, bool):
            raise HomeserviceInputError("audio", "must be true or false")
        if not isinstance(self.items_per_visit, int) or isinstance(self.items_per_visit, bool) or not 1 <= self.items_per_visit <= 20:
            raise HomeserviceInputError("items_per_visit", "must be a whole number from 1 to 20")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.member_id, self.home_route_id, self.large_print, self.audio, self.items_per_visit,)

    @classmethod
    def from_row(cls, row: tuple) -> "HomeReaderProfile":
        """A record read back from the table."""
        return cls(id=row[0], member_id=row[1], home_route_id=row[2], large_print=row[3], audio=row[4], items_per_visit=row[5])


@dataclass
class HomeVisit:
    """One row of homeservice_home_visits."""

    id: str
    home_route_id: str
    home_reader_profile_id: str
    visit_date: str
    status: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise HomeserviceInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.home_route_id, str) or not _ID.fullmatch(self.home_route_id):
            raise HomeserviceInputError("home_route_id", "must be the id of a home route")
        if not isinstance(self.home_reader_profile_id, str) or not _ID.fullmatch(self.home_reader_profile_id):
            raise HomeserviceInputError("home_reader_profile_id", "must be the id of a home reader profile")
        if not _homeservice_date_ok(self.visit_date):
            raise HomeserviceInputError("visit_date", "must be a date written YYYY-MM-DD")
        if self.status not in HOME_VISIT_STATES:
            raise HomeserviceInputError("status", "must be one of " + ", ".join(HOME_VISIT_STATES))

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.home_route_id, self.home_reader_profile_id, self.visit_date, self.status,)

    @classmethod
    def from_row(cls, row: tuple) -> "HomeVisit":
        """A record read back from the table."""
        return cls(id=row[0], home_route_id=row[1], home_reader_profile_id=row[2], visit_date=row[3], status=row[4])


@dataclass
class VisitItem:
    """One row of homeservice_visit_items."""

    id: str
    home_visit_id: str
    copy_id: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise HomeserviceInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.home_visit_id, str) or not _ID.fullmatch(self.home_visit_id):
            raise HomeserviceInputError("home_visit_id", "must be the id of a home visit")
        if not isinstance(self.copy_id, str) or not _ID.fullmatch(self.copy_id):
            raise HomeserviceInputError("copy_id", "must be the id of a copy")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.home_visit_id, self.copy_id,)

    @classmethod
    def from_row(cls, row: tuple) -> "VisitItem":
        """A record read back from the table."""
        return cls(id=row[0], home_visit_id=row[1], copy_id=row[2])


@dataclass
class DriverShift:
    """One row of homeservice_driver_shifts."""

    id: str
    home_route_id: str
    shift_date: str
    starts_at: str
    stops_planned: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise HomeserviceInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.home_route_id, str) or not _ID.fullmatch(self.home_route_id):
            raise HomeserviceInputError("home_route_id", "must be the id of a home route")
        if not _homeservice_date_ok(self.shift_date):
            raise HomeserviceInputError("shift_date", "must be a date written YYYY-MM-DD")
        if not isinstance(self.starts_at, str) or not _TIME.fullmatch(self.starts_at):
            raise HomeserviceInputError("starts_at", "must be a time written HH:MM")
        if not isinstance(self.stops_planned, int) or isinstance(self.stops_planned, bool) or not 1 <= self.stops_planned <= 40:
            raise HomeserviceInputError("stops_planned", "must be a whole number from 1 to 40")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.home_route_id, self.shift_date, self.starts_at, self.stops_planned,)

    @classmethod
    def from_row(cls, row: tuple) -> "DriverShift":
        """A record read back from the table."""
        return cls(id=row[0], home_route_id=row[1], shift_date=row[2], starts_at=row[3], stops_planned=row[4])
