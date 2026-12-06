"""Records of public computers: public computers, computer bookings, print price bands, print jobs, print allowances."""
import re
from dataclasses import dataclass
from datetime import date

from loans.publicpc.errors import PublicpcInputError

_ID = re.compile(r"[A-Za-z0-9-]{1,24}")
_CODE = re.compile(r"[A-Z0-9-]+")
_TIME = re.compile(r"([01][0-9]|2[0-3]):[0-5][0-9]")



def _publicpc_date_ok(value: object) -> bool:
    if not isinstance(value, str) or len(value) != 10:
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


@dataclass
class PublicComputer:
    """One row of publicpc_public_computers."""

    id: str
    branch_id: str
    asset_tag: str
    accessible: bool

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise PublicpcInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.branch_id, str) or not _ID.fullmatch(self.branch_id):
            raise PublicpcInputError("branch_id", "must be the id of a branch")
        if not isinstance(self.asset_tag, str) or not 1 <= len(self.asset_tag) <= 16 or not _CODE.fullmatch(self.asset_tag):
            raise PublicpcInputError("asset_tag", "must be 1 to 16 capital letters, digits or dashes")
        if not isinstance(self.accessible, bool):
            raise PublicpcInputError("accessible", "must be true or false")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.branch_id, self.asset_tag, self.accessible,)

    @classmethod
    def from_row(cls, row: tuple) -> "PublicComputer":
        """A record read back from the table."""
        return cls(id=row[0], branch_id=row[1], asset_tag=row[2], accessible=row[3])


@dataclass
class ComputerBooking:
    """One row of publicpc_computer_bookings."""

    id: str
    public_computer_id: str
    member_id: str
    booked_for: str
    starts_at: str
    minutes: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise PublicpcInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.public_computer_id, str) or not _ID.fullmatch(self.public_computer_id):
            raise PublicpcInputError("public_computer_id", "must be the id of a public computer")
        if not isinstance(self.member_id, str) or not 1 <= len(self.member_id) <= 12 or not _CODE.fullmatch(self.member_id):
            raise PublicpcInputError("member_id", "must be 1 to 12 capital letters, digits or dashes")
        if not _publicpc_date_ok(self.booked_for):
            raise PublicpcInputError("booked_for", "must be a date written YYYY-MM-DD")
        if not isinstance(self.starts_at, str) or not _TIME.fullmatch(self.starts_at):
            raise PublicpcInputError("starts_at", "must be a time written HH:MM")
        if not isinstance(self.minutes, int) or isinstance(self.minutes, bool) or not 15 <= self.minutes <= 240:
            raise PublicpcInputError("minutes", "must be a whole number from 15 to 240")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.public_computer_id, self.member_id, self.booked_for, self.starts_at, self.minutes,)

    @classmethod
    def from_row(cls, row: tuple) -> "ComputerBooking":
        """A record read back from the table."""
        return cls(id=row[0], public_computer_id=row[1], member_id=row[2], booked_for=row[3], starts_at=row[4], minutes=row[5])


@dataclass
class PrintPriceBand:
    """One row of publicpc_print_price_bands."""

    id: str
    code: str
    label: str
    pence_per_page: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise PublicpcInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.code, str) or not 1 <= len(self.code) <= 8 or not _CODE.fullmatch(self.code):
            raise PublicpcInputError("code", "must be 1 to 8 capital letters, digits or dashes")
        if not isinstance(self.label, str) or not 1 <= len(self.label) <= 40:
            raise PublicpcInputError("label", "must be 1 to 40 characters")
        if not isinstance(self.pence_per_page, int) or isinstance(self.pence_per_page, bool) or self.pence_per_page < 0:
            raise PublicpcInputError("pence_per_page", "must be a whole number of pence, zero or more")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.code, self.label, self.pence_per_page,)

    @classmethod
    def from_row(cls, row: tuple) -> "PrintPriceBand":
        """A record read back from the table."""
        return cls(id=row[0], code=row[1], label=row[2], pence_per_page=row[3])


@dataclass
class PrintJob:
    """One row of publicpc_print_jobs."""

    id: str
    public_computer_id: str
    print_price_band_id: str
    pages: int
    printed_on: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise PublicpcInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.public_computer_id, str) or not _ID.fullmatch(self.public_computer_id):
            raise PublicpcInputError("public_computer_id", "must be the id of a public computer")
        if not isinstance(self.print_price_band_id, str) or not _ID.fullmatch(self.print_price_band_id):
            raise PublicpcInputError("print_price_band_id", "must be the id of a print price band")
        if not isinstance(self.pages, int) or isinstance(self.pages, bool) or not 1 <= self.pages <= 500:
            raise PublicpcInputError("pages", "must be a whole number from 1 to 500")
        if not _publicpc_date_ok(self.printed_on):
            raise PublicpcInputError("printed_on", "must be a date written YYYY-MM-DD")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.public_computer_id, self.print_price_band_id, self.pages, self.printed_on,)

    @classmethod
    def from_row(cls, row: tuple) -> "PrintJob":
        """A record read back from the table."""
        return cls(id=row[0], public_computer_id=row[1], print_price_band_id=row[2], pages=row[3], printed_on=row[4])


@dataclass
class PrintAllowance:
    """One row of publicpc_print_allowances."""

    id: str
    member_id: str
    allowance_month: str
    free_pages: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise PublicpcInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.member_id, str) or not 1 <= len(self.member_id) <= 12 or not _CODE.fullmatch(self.member_id):
            raise PublicpcInputError("member_id", "must be 1 to 12 capital letters, digits or dashes")
        if not isinstance(self.allowance_month, str) or not 1 <= len(self.allowance_month) <= 7 or not _CODE.fullmatch(self.allowance_month):
            raise PublicpcInputError("allowance_month", "must be 1 to 7 capital letters, digits or dashes")
        if not isinstance(self.free_pages, int) or isinstance(self.free_pages, bool) or not 0 <= self.free_pages <= 200:
            raise PublicpcInputError("free_pages", "must be a whole number from 0 to 200")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.member_id, self.allowance_month, self.free_pages,)

    @classmethod
    def from_row(cls, row: tuple) -> "PrintAllowance":
        """A record read back from the table."""
        return cls(id=row[0], member_id=row[1], allowance_month=row[2], free_pages=row[3])
