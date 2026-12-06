"""Records of stocktake: shelf counts, shelf count lines, count discrepancies, copy withdrawals, copy repairs."""
import re
from dataclasses import dataclass
from datetime import date

from loans.stocktake.errors import StocktakeInputError

_ID = re.compile(r"[A-Za-z0-9-]{1,24}")
_CODE = re.compile(r"[A-Z0-9-]+")
_TIME = re.compile(r"([01][0-9]|2[0-3]):[0-5][0-9]")

SHELF_COUNT_STATES = ('open', 'closed',)


def _stocktake_date_ok(value: object) -> bool:
    if not isinstance(value, str) or len(value) != 10:
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


@dataclass
class ShelfCount:
    """One row of stocktake_shelf_counts."""

    id: str
    branch_id: str
    started_on: str
    status: str
    finished_on: str | None = None

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise StocktakeInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.branch_id, str) or not _ID.fullmatch(self.branch_id):
            raise StocktakeInputError("branch_id", "must be the id of a branch")
        if not _stocktake_date_ok(self.started_on):
            raise StocktakeInputError("started_on", "must be a date written YYYY-MM-DD")
        if self.status not in SHELF_COUNT_STATES:
            raise StocktakeInputError("status", "must be one of " + ", ".join(SHELF_COUNT_STATES))
        if self.finished_on is not None:
            if not _stocktake_date_ok(self.finished_on):
                raise StocktakeInputError("finished_on", "must be a date written YYYY-MM-DD")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.branch_id, self.started_on, self.status, self.finished_on,)

    @classmethod
    def from_row(cls, row: tuple) -> "ShelfCount":
        """A record read back from the table."""
        return cls(id=row[0], branch_id=row[1], started_on=row[2], status=row[3], finished_on=row[4])


@dataclass
class ShelfCountLine:
    """One row of stocktake_shelf_count_lines."""

    id: str
    shelf_count_id: str
    shelf_mark: str
    copies_scanned: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise StocktakeInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.shelf_count_id, str) or not _ID.fullmatch(self.shelf_count_id):
            raise StocktakeInputError("shelf_count_id", "must be the id of a shelf count")
        if not isinstance(self.shelf_mark, str) or not 1 <= len(self.shelf_mark) <= 24:
            raise StocktakeInputError("shelf_mark", "must be 1 to 24 characters")
        if not isinstance(self.copies_scanned, int) or isinstance(self.copies_scanned, bool) or not 0 <= self.copies_scanned <= 2000:
            raise StocktakeInputError("copies_scanned", "must be a whole number from 0 to 2000")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.shelf_count_id, self.shelf_mark, self.copies_scanned,)

    @classmethod
    def from_row(cls, row: tuple) -> "ShelfCountLine":
        """A record read back from the table."""
        return cls(id=row[0], shelf_count_id=row[1], shelf_mark=row[2], copies_scanned=row[3])


@dataclass
class CountDiscrepancy:
    """One row of stocktake_count_discrepancies."""

    id: str
    shelf_count_id: str
    copy_id: str
    kind_code: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise StocktakeInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.shelf_count_id, str) or not _ID.fullmatch(self.shelf_count_id):
            raise StocktakeInputError("shelf_count_id", "must be the id of a shelf count")
        if not isinstance(self.copy_id, str) or not _ID.fullmatch(self.copy_id):
            raise StocktakeInputError("copy_id", "must be the id of a copy")
        if not isinstance(self.kind_code, str) or not 1 <= len(self.kind_code) <= 12 or not _CODE.fullmatch(self.kind_code):
            raise StocktakeInputError("kind_code", "must be 1 to 12 capital letters, digits or dashes")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.shelf_count_id, self.copy_id, self.kind_code,)

    @classmethod
    def from_row(cls, row: tuple) -> "CountDiscrepancy":
        """A record read back from the table."""
        return cls(id=row[0], shelf_count_id=row[1], copy_id=row[2], kind_code=row[3])


@dataclass
class CopyWithdrawal:
    """One row of stocktake_copy_withdrawals."""

    id: str
    copy_id: str
    withdrawn_on: str
    reason_code: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise StocktakeInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.copy_id, str) or not _ID.fullmatch(self.copy_id):
            raise StocktakeInputError("copy_id", "must be the id of a copy")
        if not _stocktake_date_ok(self.withdrawn_on):
            raise StocktakeInputError("withdrawn_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.reason_code, str) or not 1 <= len(self.reason_code) <= 12 or not _CODE.fullmatch(self.reason_code):
            raise StocktakeInputError("reason_code", "must be 1 to 12 capital letters, digits or dashes")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.copy_id, self.withdrawn_on, self.reason_code,)

    @classmethod
    def from_row(cls, row: tuple) -> "CopyWithdrawal":
        """A record read back from the table."""
        return cls(id=row[0], copy_id=row[1], withdrawn_on=row[2], reason_code=row[3])


@dataclass
class CopyRepair:
    """One row of stocktake_copy_repairs."""

    id: str
    copy_id: str
    sent_on: str
    binder_ref: str
    returned_on: str | None = None

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise StocktakeInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.copy_id, str) or not _ID.fullmatch(self.copy_id):
            raise StocktakeInputError("copy_id", "must be the id of a copy")
        if not _stocktake_date_ok(self.sent_on):
            raise StocktakeInputError("sent_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.binder_ref, str) or not 1 <= len(self.binder_ref) <= 16 or not _CODE.fullmatch(self.binder_ref):
            raise StocktakeInputError("binder_ref", "must be 1 to 16 capital letters, digits or dashes")
        if self.returned_on is not None:
            if not _stocktake_date_ok(self.returned_on):
                raise StocktakeInputError("returned_on", "must be a date written YYYY-MM-DD")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.copy_id, self.sent_on, self.binder_ref, self.returned_on,)

    @classmethod
    def from_row(cls, row: tuple) -> "CopyRepair":
        """A record read back from the table."""
        return cls(id=row[0], copy_id=row[1], sent_on=row[2], binder_ref=row[3], returned_on=row[4])
