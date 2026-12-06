"""Records of facilities: buildings, building assets, fault reports, service contracts, safety inspections."""
import re
from dataclasses import dataclass
from datetime import date

from loans.facilities.errors import FacilitiesInputError

_ID = re.compile(r"[A-Za-z0-9-]{1,24}")
_CODE = re.compile(r"[A-Z0-9-]+")
_TIME = re.compile(r"([01][0-9]|2[0-3]):[0-5][0-9]")

FAULT_REPORT_STATES = ('reported', 'assigned', 'fixed', 'closed',)


def _facilities_date_ok(value: object) -> bool:
    if not isinstance(value, str) or len(value) != 10:
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


@dataclass
class Building:
    """One row of facilities_buildings."""

    id: str
    branch_id: str
    label: str
    built_year: int
    listed: bool

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise FacilitiesInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.branch_id, str) or not _ID.fullmatch(self.branch_id):
            raise FacilitiesInputError("branch_id", "must be the id of a branch")
        if not isinstance(self.label, str) or not 1 <= len(self.label) <= 80:
            raise FacilitiesInputError("label", "must be 1 to 80 characters")
        if not isinstance(self.built_year, int) or isinstance(self.built_year, bool) or not 1800 <= self.built_year <= 2100:
            raise FacilitiesInputError("built_year", "must be a whole number from 1800 to 2100")
        if not isinstance(self.listed, bool):
            raise FacilitiesInputError("listed", "must be true or false")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.branch_id, self.label, self.built_year, self.listed,)

    @classmethod
    def from_row(cls, row: tuple) -> "Building":
        """A record read back from the table."""
        return cls(id=row[0], branch_id=row[1], label=row[2], built_year=row[3], listed=row[4])


@dataclass
class BuildingAsset:
    """One row of facilities_building_assets."""

    id: str
    building_id: str
    asset_tag: str
    kind_code: str
    installed_on: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise FacilitiesInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.building_id, str) or not _ID.fullmatch(self.building_id):
            raise FacilitiesInputError("building_id", "must be the id of a building")
        if not isinstance(self.asset_tag, str) or not 1 <= len(self.asset_tag) <= 16 or not _CODE.fullmatch(self.asset_tag):
            raise FacilitiesInputError("asset_tag", "must be 1 to 16 capital letters, digits or dashes")
        if not isinstance(self.kind_code, str) or not 1 <= len(self.kind_code) <= 12 or not _CODE.fullmatch(self.kind_code):
            raise FacilitiesInputError("kind_code", "must be 1 to 12 capital letters, digits or dashes")
        if not _facilities_date_ok(self.installed_on):
            raise FacilitiesInputError("installed_on", "must be a date written YYYY-MM-DD")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.building_id, self.asset_tag, self.kind_code, self.installed_on,)

    @classmethod
    def from_row(cls, row: tuple) -> "BuildingAsset":
        """A record read back from the table."""
        return cls(id=row[0], building_id=row[1], asset_tag=row[2], kind_code=row[3], installed_on=row[4])


@dataclass
class FaultReport:
    """One row of facilities_fault_reports."""

    id: str
    building_asset_id: str
    reported_on: str
    priority: int
    status: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise FacilitiesInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.building_asset_id, str) or not _ID.fullmatch(self.building_asset_id):
            raise FacilitiesInputError("building_asset_id", "must be the id of a building asset")
        if not _facilities_date_ok(self.reported_on):
            raise FacilitiesInputError("reported_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.priority, int) or isinstance(self.priority, bool) or not 1 <= self.priority <= 4:
            raise FacilitiesInputError("priority", "must be a whole number from 1 to 4")
        if self.status not in FAULT_REPORT_STATES:
            raise FacilitiesInputError("status", "must be one of " + ", ".join(FAULT_REPORT_STATES))

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.building_asset_id, self.reported_on, self.priority, self.status,)

    @classmethod
    def from_row(cls, row: tuple) -> "FaultReport":
        """A record read back from the table."""
        return cls(id=row[0], building_asset_id=row[1], reported_on=row[2], priority=row[3], status=row[4])


@dataclass
class ServiceContract:
    """One row of facilities_service_contracts."""

    id: str
    contractor_code: str
    kind_code: str
    starts_on: str
    ends_on: str
    annual_pence: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise FacilitiesInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.contractor_code, str) or not 1 <= len(self.contractor_code) <= 12 or not _CODE.fullmatch(self.contractor_code):
            raise FacilitiesInputError("contractor_code", "must be 1 to 12 capital letters, digits or dashes")
        if not isinstance(self.kind_code, str) or not 1 <= len(self.kind_code) <= 12 or not _CODE.fullmatch(self.kind_code):
            raise FacilitiesInputError("kind_code", "must be 1 to 12 capital letters, digits or dashes")
        if not _facilities_date_ok(self.starts_on):
            raise FacilitiesInputError("starts_on", "must be a date written YYYY-MM-DD")
        if not _facilities_date_ok(self.ends_on):
            raise FacilitiesInputError("ends_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.annual_pence, int) or isinstance(self.annual_pence, bool) or self.annual_pence < 0:
            raise FacilitiesInputError("annual_pence", "must be a whole number of pence, zero or more")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.contractor_code, self.kind_code, self.starts_on, self.ends_on, self.annual_pence,)

    @classmethod
    def from_row(cls, row: tuple) -> "ServiceContract":
        """A record read back from the table."""
        return cls(id=row[0], contractor_code=row[1], kind_code=row[2], starts_on=row[3], ends_on=row[4], annual_pence=row[5])


@dataclass
class SafetyInspection:
    """One row of facilities_safety_inspections."""

    id: str
    building_id: str
    inspected_on: str
    kind_code: str
    passed: bool

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise FacilitiesInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.building_id, str) or not _ID.fullmatch(self.building_id):
            raise FacilitiesInputError("building_id", "must be the id of a building")
        if not _facilities_date_ok(self.inspected_on):
            raise FacilitiesInputError("inspected_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.kind_code, str) or not 1 <= len(self.kind_code) <= 12 or not _CODE.fullmatch(self.kind_code):
            raise FacilitiesInputError("kind_code", "must be 1 to 12 capital letters, digits or dashes")
        if not isinstance(self.passed, bool):
            raise FacilitiesInputError("passed", "must be true or false")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.building_id, self.inspected_on, self.kind_code, self.passed,)

    @classmethod
    def from_row(cls, row: tuple) -> "SafetyInspection":
        """A record read back from the table."""
        return cls(id=row[0], building_id=row[1], inspected_on=row[2], kind_code=row[3], passed=row[4])
