"""Records of branches: branches, opening sessions, closures, service counters, mobile stops."""
import re
from dataclasses import dataclass
from datetime import date

from loans.branches.errors import BranchesInputError

_ID = re.compile(r"[A-Za-z0-9-]{1,24}")
_CODE = re.compile(r"[A-Z0-9-]+")
_TIME = re.compile(r"([01][0-9]|2[0-3]):[0-5][0-9]")



def _branches_date_ok(value: object) -> bool:
    if not isinstance(value, str) or len(value) != 10:
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


@dataclass
class Branch:
    """One row of branches_branches."""

    id: str
    code: str
    name: str
    region_code: str
    opened_on: str
    floor_area_m2: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise BranchesInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.code, str) or not 1 <= len(self.code) <= 8 or not _CODE.fullmatch(self.code):
            raise BranchesInputError("code", "must be 1 to 8 capital letters, digits or dashes")
        if not isinstance(self.name, str) or not 1 <= len(self.name) <= 80:
            raise BranchesInputError("name", "must be 1 to 80 characters")
        if not isinstance(self.region_code, str) or not 1 <= len(self.region_code) <= 8 or not _CODE.fullmatch(self.region_code):
            raise BranchesInputError("region_code", "must be 1 to 8 capital letters, digits or dashes")
        if not _branches_date_ok(self.opened_on):
            raise BranchesInputError("opened_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.floor_area_m2, int) or isinstance(self.floor_area_m2, bool) or not 20 <= self.floor_area_m2 <= 20000:
            raise BranchesInputError("floor_area_m2", "must be a whole number from 20 to 20000")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.code, self.name, self.region_code, self.opened_on, self.floor_area_m2,)

    @classmethod
    def from_row(cls, row: tuple) -> "Branch":
        """A record read back from the table."""
        return cls(id=row[0], code=row[1], name=row[2], region_code=row[3], opened_on=row[4], floor_area_m2=row[5])


@dataclass
class OpeningSession:
    """One row of branches_opening_sessions."""

    id: str
    branch_id: str
    weekday: int
    opens_at: str
    closes_at: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise BranchesInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.branch_id, str) or not _ID.fullmatch(self.branch_id):
            raise BranchesInputError("branch_id", "must be the id of a branch")
        if not isinstance(self.weekday, int) or isinstance(self.weekday, bool) or not 0 <= self.weekday <= 6:
            raise BranchesInputError("weekday", "must be a whole number from 0 to 6")
        if not isinstance(self.opens_at, str) or not _TIME.fullmatch(self.opens_at):
            raise BranchesInputError("opens_at", "must be a time written HH:MM")
        if not isinstance(self.closes_at, str) or not _TIME.fullmatch(self.closes_at):
            raise BranchesInputError("closes_at", "must be a time written HH:MM")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.branch_id, self.weekday, self.opens_at, self.closes_at,)

    @classmethod
    def from_row(cls, row: tuple) -> "OpeningSession":
        """A record read back from the table."""
        return cls(id=row[0], branch_id=row[1], weekday=row[2], opens_at=row[3], closes_at=row[4])


@dataclass
class Closure:
    """One row of branches_closures."""

    id: str
    branch_id: str
    starts_on: str
    ends_on: str
    reason_code: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise BranchesInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.branch_id, str) or not _ID.fullmatch(self.branch_id):
            raise BranchesInputError("branch_id", "must be the id of a branch")
        if not _branches_date_ok(self.starts_on):
            raise BranchesInputError("starts_on", "must be a date written YYYY-MM-DD")
        if not _branches_date_ok(self.ends_on):
            raise BranchesInputError("ends_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.reason_code, str) or not 1 <= len(self.reason_code) <= 12 or not _CODE.fullmatch(self.reason_code):
            raise BranchesInputError("reason_code", "must be 1 to 12 capital letters, digits or dashes")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.branch_id, self.starts_on, self.ends_on, self.reason_code,)

    @classmethod
    def from_row(cls, row: tuple) -> "Closure":
        """A record read back from the table."""
        return cls(id=row[0], branch_id=row[1], starts_on=row[2], ends_on=row[3], reason_code=row[4])


@dataclass
class ServiceCounter:
    """One row of branches_service_counters."""

    id: str
    branch_id: str
    label: str
    self_service: bool

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise BranchesInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.branch_id, str) or not _ID.fullmatch(self.branch_id):
            raise BranchesInputError("branch_id", "must be the id of a branch")
        if not isinstance(self.label, str) or not 1 <= len(self.label) <= 40:
            raise BranchesInputError("label", "must be 1 to 40 characters")
        if not isinstance(self.self_service, bool):
            raise BranchesInputError("self_service", "must be true or false")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.branch_id, self.label, self.self_service,)

    @classmethod
    def from_row(cls, row: tuple) -> "ServiceCounter":
        """A record read back from the table."""
        return cls(id=row[0], branch_id=row[1], label=row[2], self_service=row[3])


@dataclass
class MobileStop:
    """One row of branches_mobile_stops."""

    id: str
    route_code: str
    stop_label: str
    weekday: int
    arrives_at: str
    minutes_parked: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise BranchesInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.route_code, str) or not 1 <= len(self.route_code) <= 8 or not _CODE.fullmatch(self.route_code):
            raise BranchesInputError("route_code", "must be 1 to 8 capital letters, digits or dashes")
        if not isinstance(self.stop_label, str) or not 1 <= len(self.stop_label) <= 80:
            raise BranchesInputError("stop_label", "must be 1 to 80 characters")
        if not isinstance(self.weekday, int) or isinstance(self.weekday, bool) or not 0 <= self.weekday <= 6:
            raise BranchesInputError("weekday", "must be a whole number from 0 to 6")
        if not isinstance(self.arrives_at, str) or not _TIME.fullmatch(self.arrives_at):
            raise BranchesInputError("arrives_at", "must be a time written HH:MM")
        if not isinstance(self.minutes_parked, int) or isinstance(self.minutes_parked, bool) or not 5 <= self.minutes_parked <= 240:
            raise BranchesInputError("minutes_parked", "must be a whole number from 5 to 240")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.route_code, self.stop_label, self.weekday, self.arrives_at, self.minutes_parked,)

    @classmethod
    def from_row(cls, row: tuple) -> "MobileStop":
        """A record read back from the table."""
        return cls(id=row[0], route_code=row[1], stop_label=row[2], weekday=row[3], arrives_at=row[4], minutes_parked=row[5])
