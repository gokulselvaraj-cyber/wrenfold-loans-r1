"""Records of stock rotation: rotation plans, rotation batches, rotation lines, weeding lists, weeding lines."""
import re
from dataclasses import dataclass
from datetime import date

from loans.rotation.errors import RotationInputError

_ID = re.compile(r"[A-Za-z0-9-]{1,24}")
_CODE = re.compile(r"[A-Z0-9-]+")
_TIME = re.compile(r"([01][0-9]|2[0-3]):[0-5][0-9]")

ROTATION_BATCH_STATES = ('planned', 'sent', 'arrived', 'lapsed',)
WEEDING_LIST_STATES = ('draft', 'approved', 'done',)


def _rotation_date_ok(value: object) -> bool:
    if not isinstance(value, str) or len(value) != 10:
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


@dataclass
class RotationPlan:
    """One row of rotation_rotation_plans."""

    id: str
    label: str
    starts_on: str
    ends_on: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise RotationInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.label, str) or not 1 <= len(self.label) <= 80:
            raise RotationInputError("label", "must be 1 to 80 characters")
        if not _rotation_date_ok(self.starts_on):
            raise RotationInputError("starts_on", "must be a date written YYYY-MM-DD")
        if not _rotation_date_ok(self.ends_on):
            raise RotationInputError("ends_on", "must be a date written YYYY-MM-DD")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.label, self.starts_on, self.ends_on,)

    @classmethod
    def from_row(cls, row: tuple) -> "RotationPlan":
        """A record read back from the table."""
        return cls(id=row[0], label=row[1], starts_on=row[2], ends_on=row[3])


@dataclass
class RotationBatch:
    """One row of rotation_rotation_batches."""

    id: str
    rotation_plan_id: str
    from_branch_id: str
    to_branch_id: str
    planned_on: str
    status: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise RotationInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.rotation_plan_id, str) or not _ID.fullmatch(self.rotation_plan_id):
            raise RotationInputError("rotation_plan_id", "must be the id of a rotation plan")
        if not isinstance(self.from_branch_id, str) or not _ID.fullmatch(self.from_branch_id):
            raise RotationInputError("from_branch_id", "must be the id of a branch")
        if not isinstance(self.to_branch_id, str) or not _ID.fullmatch(self.to_branch_id):
            raise RotationInputError("to_branch_id", "must be the id of a branch")
        if not _rotation_date_ok(self.planned_on):
            raise RotationInputError("planned_on", "must be a date written YYYY-MM-DD")
        if self.status not in ROTATION_BATCH_STATES:
            raise RotationInputError("status", "must be one of " + ", ".join(ROTATION_BATCH_STATES))

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.rotation_plan_id, self.from_branch_id, self.to_branch_id, self.planned_on, self.status,)

    @classmethod
    def from_row(cls, row: tuple) -> "RotationBatch":
        """A record read back from the table."""
        return cls(id=row[0], rotation_plan_id=row[1], from_branch_id=row[2], to_branch_id=row[3], planned_on=row[4], status=row[5])


@dataclass
class RotationLine:
    """One row of rotation_rotation_lines."""

    id: str
    rotation_batch_id: str
    copy_id: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise RotationInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.rotation_batch_id, str) or not _ID.fullmatch(self.rotation_batch_id):
            raise RotationInputError("rotation_batch_id", "must be the id of a rotation batch")
        if not isinstance(self.copy_id, str) or not _ID.fullmatch(self.copy_id):
            raise RotationInputError("copy_id", "must be the id of a copy")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.rotation_batch_id, self.copy_id,)

    @classmethod
    def from_row(cls, row: tuple) -> "RotationLine":
        """A record read back from the table."""
        return cls(id=row[0], rotation_batch_id=row[1], copy_id=row[2])


@dataclass
class WeedingList:
    """One row of rotation_weeding_lists."""

    id: str
    branch_id: str
    prepared_on: str
    status: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise RotationInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.branch_id, str) or not _ID.fullmatch(self.branch_id):
            raise RotationInputError("branch_id", "must be the id of a branch")
        if not _rotation_date_ok(self.prepared_on):
            raise RotationInputError("prepared_on", "must be a date written YYYY-MM-DD")
        if self.status not in WEEDING_LIST_STATES:
            raise RotationInputError("status", "must be one of " + ", ".join(WEEDING_LIST_STATES))

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.branch_id, self.prepared_on, self.status,)

    @classmethod
    def from_row(cls, row: tuple) -> "WeedingList":
        """A record read back from the table."""
        return cls(id=row[0], branch_id=row[1], prepared_on=row[2], status=row[3])


@dataclass
class WeedingLine:
    """One row of rotation_weeding_lines."""

    id: str
    weeding_list_id: str
    copy_id: str
    reason_code: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise RotationInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.weeding_list_id, str) or not _ID.fullmatch(self.weeding_list_id):
            raise RotationInputError("weeding_list_id", "must be the id of a weeding list")
        if not isinstance(self.copy_id, str) or not _ID.fullmatch(self.copy_id):
            raise RotationInputError("copy_id", "must be the id of a copy")
        if not isinstance(self.reason_code, str) or not 1 <= len(self.reason_code) <= 12 or not _CODE.fullmatch(self.reason_code):
            raise RotationInputError("reason_code", "must be 1 to 12 capital letters, digits or dashes")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.weeding_list_id, self.copy_id, self.reason_code,)

    @classmethod
    def from_row(cls, row: tuple) -> "WeedingLine":
        """A record read back from the table."""
        return cls(id=row[0], weeding_list_id=row[1], copy_id=row[2], reason_code=row[3])
