"""Records of transfers: van runs, transfer requests, crates, crate lines, crate receipts."""
import re
from dataclasses import dataclass
from datetime import date

from loans.transfers.errors import TransfersInputError

_ID = re.compile(r"[A-Za-z0-9-]{1,24}")
_CODE = re.compile(r"[A-Z0-9-]+")
_TIME = re.compile(r"([01][0-9]|2[0-3]):[0-5][0-9]")

TRANSFER_REQUEST_STATES = ('requested', 'packed', 'delivered', 'lapsed',)


def _transfers_date_ok(value: object) -> bool:
    if not isinstance(value, str) or len(value) != 10:
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


@dataclass
class VanRun:
    """One row of transfers_van_runs."""

    id: str
    route_code: str
    run_date: str
    departs_at: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise TransfersInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.route_code, str) or not 1 <= len(self.route_code) <= 8 or not _CODE.fullmatch(self.route_code):
            raise TransfersInputError("route_code", "must be 1 to 8 capital letters, digits or dashes")
        if not _transfers_date_ok(self.run_date):
            raise TransfersInputError("run_date", "must be a date written YYYY-MM-DD")
        if not isinstance(self.departs_at, str) or not _TIME.fullmatch(self.departs_at):
            raise TransfersInputError("departs_at", "must be a time written HH:MM")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.route_code, self.run_date, self.departs_at,)

    @classmethod
    def from_row(cls, row: tuple) -> "VanRun":
        """A record read back from the table."""
        return cls(id=row[0], route_code=row[1], run_date=row[2], departs_at=row[3])


@dataclass
class TransferRequest:
    """One row of transfers_transfer_requests."""

    id: str
    copy_id: str
    from_branch_id: str
    to_branch_id: str
    requested_on: str
    status: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise TransfersInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.copy_id, str) or not _ID.fullmatch(self.copy_id):
            raise TransfersInputError("copy_id", "must be the id of a copy")
        if not isinstance(self.from_branch_id, str) or not _ID.fullmatch(self.from_branch_id):
            raise TransfersInputError("from_branch_id", "must be the id of a branch")
        if not isinstance(self.to_branch_id, str) or not _ID.fullmatch(self.to_branch_id):
            raise TransfersInputError("to_branch_id", "must be the id of a branch")
        if not _transfers_date_ok(self.requested_on):
            raise TransfersInputError("requested_on", "must be a date written YYYY-MM-DD")
        if self.status not in TRANSFER_REQUEST_STATES:
            raise TransfersInputError("status", "must be one of " + ", ".join(TRANSFER_REQUEST_STATES))

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.copy_id, self.from_branch_id, self.to_branch_id, self.requested_on, self.status,)

    @classmethod
    def from_row(cls, row: tuple) -> "TransferRequest":
        """A record read back from the table."""
        return cls(id=row[0], copy_id=row[1], from_branch_id=row[2], to_branch_id=row[3], requested_on=row[4], status=row[5])


@dataclass
class Crate:
    """One row of transfers_crates."""

    id: str
    label: str
    van_run_id: str
    from_branch_id: str
    to_branch_id: str
    sealed_on: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise TransfersInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.label, str) or not 1 <= len(self.label) <= 12 or not _CODE.fullmatch(self.label):
            raise TransfersInputError("label", "must be 1 to 12 capital letters, digits or dashes")
        if not isinstance(self.van_run_id, str) or not _ID.fullmatch(self.van_run_id):
            raise TransfersInputError("van_run_id", "must be the id of a van run")
        if not isinstance(self.from_branch_id, str) or not _ID.fullmatch(self.from_branch_id):
            raise TransfersInputError("from_branch_id", "must be the id of a branch")
        if not isinstance(self.to_branch_id, str) or not _ID.fullmatch(self.to_branch_id):
            raise TransfersInputError("to_branch_id", "must be the id of a branch")
        if not _transfers_date_ok(self.sealed_on):
            raise TransfersInputError("sealed_on", "must be a date written YYYY-MM-DD")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.label, self.van_run_id, self.from_branch_id, self.to_branch_id, self.sealed_on,)

    @classmethod
    def from_row(cls, row: tuple) -> "Crate":
        """A record read back from the table."""
        return cls(id=row[0], label=row[1], van_run_id=row[2], from_branch_id=row[3], to_branch_id=row[4], sealed_on=row[5])


@dataclass
class CrateLine:
    """One row of transfers_crate_lines."""

    id: str
    crate_id: str
    transfer_request_id: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise TransfersInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.crate_id, str) or not _ID.fullmatch(self.crate_id):
            raise TransfersInputError("crate_id", "must be the id of a crate")
        if not isinstance(self.transfer_request_id, str) or not _ID.fullmatch(self.transfer_request_id):
            raise TransfersInputError("transfer_request_id", "must be the id of a transfer request")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.crate_id, self.transfer_request_id,)

    @classmethod
    def from_row(cls, row: tuple) -> "CrateLine":
        """A record read back from the table."""
        return cls(id=row[0], crate_id=row[1], transfer_request_id=row[2])


@dataclass
class CrateReceipt:
    """One row of transfers_crate_receipts."""

    id: str
    crate_id: str
    received_on: str
    lines_found: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise TransfersInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.crate_id, str) or not _ID.fullmatch(self.crate_id):
            raise TransfersInputError("crate_id", "must be the id of a crate")
        if not _transfers_date_ok(self.received_on):
            raise TransfersInputError("received_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.lines_found, int) or isinstance(self.lines_found, bool) or not 0 <= self.lines_found <= 500:
            raise TransfersInputError("lines_found", "must be a whole number from 0 to 500")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.crate_id, self.received_on, self.lines_found,)

    @classmethod
    def from_row(cls, row: tuple) -> "CrateReceipt":
        """A record read back from the table."""
        return cls(id=row[0], crate_id=row[1], received_on=row[2], lines_found=row[3])
