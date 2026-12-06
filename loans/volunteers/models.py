"""Records of volunteers: volunteer roles, volunteer shifts, shift signups, training modules, training records."""
import re
from dataclasses import dataclass
from datetime import date

from loans.volunteers.errors import VolunteersInputError

_ID = re.compile(r"[A-Za-z0-9-]{1,24}")
_CODE = re.compile(r"[A-Z0-9-]+")
_TIME = re.compile(r"([01][0-9]|2[0-3]):[0-5][0-9]")



def _volunteers_date_ok(value: object) -> bool:
    if not isinstance(value, str) or len(value) != 10:
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


@dataclass
class VolunteerRole:
    """One row of volunteers_volunteer_roles."""

    id: str
    code: str
    label: str
    needs_check: bool

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise VolunteersInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.code, str) or not 1 <= len(self.code) <= 12 or not _CODE.fullmatch(self.code):
            raise VolunteersInputError("code", "must be 1 to 12 capital letters, digits or dashes")
        if not isinstance(self.label, str) or not 1 <= len(self.label) <= 80:
            raise VolunteersInputError("label", "must be 1 to 80 characters")
        if not isinstance(self.needs_check, bool):
            raise VolunteersInputError("needs_check", "must be true or false")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.code, self.label, self.needs_check,)

    @classmethod
    def from_row(cls, row: tuple) -> "VolunteerRole":
        """A record read back from the table."""
        return cls(id=row[0], code=row[1], label=row[2], needs_check=row[3])


@dataclass
class VolunteerShift:
    """One row of volunteers_volunteer_shifts."""

    id: str
    volunteer_role_id: str
    branch_id: str
    shift_date: str
    starts_at: str
    hours: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise VolunteersInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.volunteer_role_id, str) or not _ID.fullmatch(self.volunteer_role_id):
            raise VolunteersInputError("volunteer_role_id", "must be the id of a volunteer role")
        if not isinstance(self.branch_id, str) or not _ID.fullmatch(self.branch_id):
            raise VolunteersInputError("branch_id", "must be the id of a branch")
        if not _volunteers_date_ok(self.shift_date):
            raise VolunteersInputError("shift_date", "must be a date written YYYY-MM-DD")
        if not isinstance(self.starts_at, str) or not _TIME.fullmatch(self.starts_at):
            raise VolunteersInputError("starts_at", "must be a time written HH:MM")
        if not isinstance(self.hours, int) or isinstance(self.hours, bool) or not 1 <= self.hours <= 8:
            raise VolunteersInputError("hours", "must be a whole number from 1 to 8")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.volunteer_role_id, self.branch_id, self.shift_date, self.starts_at, self.hours,)

    @classmethod
    def from_row(cls, row: tuple) -> "VolunteerShift":
        """A record read back from the table."""
        return cls(id=row[0], volunteer_role_id=row[1], branch_id=row[2], shift_date=row[3], starts_at=row[4], hours=row[5])


@dataclass
class ShiftSignup:
    """One row of volunteers_shift_signups."""

    id: str
    volunteer_shift_id: str
    volunteer_ref: str
    signed_up_on: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise VolunteersInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.volunteer_shift_id, str) or not _ID.fullmatch(self.volunteer_shift_id):
            raise VolunteersInputError("volunteer_shift_id", "must be the id of a volunteer shift")
        if not isinstance(self.volunteer_ref, str) or not 1 <= len(self.volunteer_ref) <= 12 or not _CODE.fullmatch(self.volunteer_ref):
            raise VolunteersInputError("volunteer_ref", "must be 1 to 12 capital letters, digits or dashes")
        if not _volunteers_date_ok(self.signed_up_on):
            raise VolunteersInputError("signed_up_on", "must be a date written YYYY-MM-DD")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.volunteer_shift_id, self.volunteer_ref, self.signed_up_on,)

    @classmethod
    def from_row(cls, row: tuple) -> "ShiftSignup":
        """A record read back from the table."""
        return cls(id=row[0], volunteer_shift_id=row[1], volunteer_ref=row[2], signed_up_on=row[3])


@dataclass
class TrainingModule:
    """One row of volunteers_training_modules."""

    id: str
    code: str
    label: str
    valid_months: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise VolunteersInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.code, str) or not 1 <= len(self.code) <= 12 or not _CODE.fullmatch(self.code):
            raise VolunteersInputError("code", "must be 1 to 12 capital letters, digits or dashes")
        if not isinstance(self.label, str) or not 1 <= len(self.label) <= 80:
            raise VolunteersInputError("label", "must be 1 to 80 characters")
        if not isinstance(self.valid_months, int) or isinstance(self.valid_months, bool) or not 1 <= self.valid_months <= 60:
            raise VolunteersInputError("valid_months", "must be a whole number from 1 to 60")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.code, self.label, self.valid_months,)

    @classmethod
    def from_row(cls, row: tuple) -> "TrainingModule":
        """A record read back from the table."""
        return cls(id=row[0], code=row[1], label=row[2], valid_months=row[3])


@dataclass
class TrainingRecord:
    """One row of volunteers_training_records."""

    id: str
    training_module_id: str
    volunteer_ref: str
    completed_on: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise VolunteersInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.training_module_id, str) or not _ID.fullmatch(self.training_module_id):
            raise VolunteersInputError("training_module_id", "must be the id of a training module")
        if not isinstance(self.volunteer_ref, str) or not 1 <= len(self.volunteer_ref) <= 12 or not _CODE.fullmatch(self.volunteer_ref):
            raise VolunteersInputError("volunteer_ref", "must be 1 to 12 capital letters, digits or dashes")
        if not _volunteers_date_ok(self.completed_on):
            raise VolunteersInputError("completed_on", "must be a date written YYYY-MM-DD")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.training_module_id, self.volunteer_ref, self.completed_on,)

    @classmethod
    def from_row(cls, row: tuple) -> "TrainingRecord":
        """A record read back from the table."""
        return cls(id=row[0], training_module_id=row[1], volunteer_ref=row[2], completed_on=row[3])
