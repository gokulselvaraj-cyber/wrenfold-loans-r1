"""Records of digital lending: digital licences, digital lendings, reader devices, licence waitlists, licence usage."""
import re
from dataclasses import dataclass
from datetime import date

from loans.digital.errors import DigitalInputError

_ID = re.compile(r"[A-Za-z0-9-]{1,24}")
_CODE = re.compile(r"[A-Z0-9-]+")
_TIME = re.compile(r"([01][0-9]|2[0-3]):[0-5][0-9]")



def _digital_date_ok(value: object) -> bool:
    if not isinstance(value, str) or len(value) != 10:
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


@dataclass
class DigitalLicence:
    """One row of digital_digital_licences."""

    id: str
    edition_id: str
    supplier_id: str
    model_code: str
    concurrent_readers: int
    expires_on: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise DigitalInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.edition_id, str) or not _ID.fullmatch(self.edition_id):
            raise DigitalInputError("edition_id", "must be the id of a edition")
        if not isinstance(self.supplier_id, str) or not _ID.fullmatch(self.supplier_id):
            raise DigitalInputError("supplier_id", "must be the id of a supplier")
        if not isinstance(self.model_code, str) or not 1 <= len(self.model_code) <= 8 or not _CODE.fullmatch(self.model_code):
            raise DigitalInputError("model_code", "must be 1 to 8 capital letters, digits or dashes")
        if not isinstance(self.concurrent_readers, int) or isinstance(self.concurrent_readers, bool) or not 1 <= self.concurrent_readers <= 100:
            raise DigitalInputError("concurrent_readers", "must be a whole number from 1 to 100")
        if not _digital_date_ok(self.expires_on):
            raise DigitalInputError("expires_on", "must be a date written YYYY-MM-DD")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.edition_id, self.supplier_id, self.model_code, self.concurrent_readers, self.expires_on,)

    @classmethod
    def from_row(cls, row: tuple) -> "DigitalLicence":
        """A record read back from the table."""
        return cls(id=row[0], edition_id=row[1], supplier_id=row[2], model_code=row[3], concurrent_readers=row[4], expires_on=row[5])


@dataclass
class DigitalLending:
    """One row of digital_digital_lendings."""

    id: str
    digital_licence_id: str
    member_id: str
    started_on: str
    ends_on: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise DigitalInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.digital_licence_id, str) or not _ID.fullmatch(self.digital_licence_id):
            raise DigitalInputError("digital_licence_id", "must be the id of a digital licence")
        if not isinstance(self.member_id, str) or not 1 <= len(self.member_id) <= 12 or not _CODE.fullmatch(self.member_id):
            raise DigitalInputError("member_id", "must be 1 to 12 capital letters, digits or dashes")
        if not _digital_date_ok(self.started_on):
            raise DigitalInputError("started_on", "must be a date written YYYY-MM-DD")
        if not _digital_date_ok(self.ends_on):
            raise DigitalInputError("ends_on", "must be a date written YYYY-MM-DD")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.digital_licence_id, self.member_id, self.started_on, self.ends_on,)

    @classmethod
    def from_row(cls, row: tuple) -> "DigitalLending":
        """A record read back from the table."""
        return cls(id=row[0], digital_licence_id=row[1], member_id=row[2], started_on=row[3], ends_on=row[4])


@dataclass
class ReaderDevice:
    """One row of digital_reader_devices."""

    id: str
    member_id: str
    platform_code: str
    registered_on: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise DigitalInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.member_id, str) or not 1 <= len(self.member_id) <= 12 or not _CODE.fullmatch(self.member_id):
            raise DigitalInputError("member_id", "must be 1 to 12 capital letters, digits or dashes")
        if not isinstance(self.platform_code, str) or not 1 <= len(self.platform_code) <= 8 or not _CODE.fullmatch(self.platform_code):
            raise DigitalInputError("platform_code", "must be 1 to 8 capital letters, digits or dashes")
        if not _digital_date_ok(self.registered_on):
            raise DigitalInputError("registered_on", "must be a date written YYYY-MM-DD")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.member_id, self.platform_code, self.registered_on,)

    @classmethod
    def from_row(cls, row: tuple) -> "ReaderDevice":
        """A record read back from the table."""
        return cls(id=row[0], member_id=row[1], platform_code=row[2], registered_on=row[3])


@dataclass
class LicenceWaitlist:
    """One row of digital_licence_waitlists."""

    id: str
    digital_licence_id: str
    member_id: str
    joined_on: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise DigitalInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.digital_licence_id, str) or not _ID.fullmatch(self.digital_licence_id):
            raise DigitalInputError("digital_licence_id", "must be the id of a digital licence")
        if not isinstance(self.member_id, str) or not 1 <= len(self.member_id) <= 12 or not _CODE.fullmatch(self.member_id):
            raise DigitalInputError("member_id", "must be 1 to 12 capital letters, digits or dashes")
        if not _digital_date_ok(self.joined_on):
            raise DigitalInputError("joined_on", "must be a date written YYYY-MM-DD")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.digital_licence_id, self.member_id, self.joined_on,)

    @classmethod
    def from_row(cls, row: tuple) -> "LicenceWaitlist":
        """A record read back from the table."""
        return cls(id=row[0], digital_licence_id=row[1], member_id=row[2], joined_on=row[3])


@dataclass
class LicenceUsage:
    """One row of digital_licence_usage."""

    id: str
    digital_licence_id: str
    usage_month: str
    lendings_counted: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise DigitalInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.digital_licence_id, str) or not _ID.fullmatch(self.digital_licence_id):
            raise DigitalInputError("digital_licence_id", "must be the id of a digital licence")
        if not isinstance(self.usage_month, str) or not 1 <= len(self.usage_month) <= 7 or not _CODE.fullmatch(self.usage_month):
            raise DigitalInputError("usage_month", "must be 1 to 7 capital letters, digits or dashes")
        if not isinstance(self.lendings_counted, int) or isinstance(self.lendings_counted, bool) or not 0 <= self.lendings_counted <= 100000:
            raise DigitalInputError("lendings_counted", "must be a whole number from 0 to 100000")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.digital_licence_id, self.usage_month, self.lendings_counted,)

    @classmethod
    def from_row(cls, row: tuple) -> "LicenceUsage":
        """A record read back from the table."""
        return cls(id=row[0], digital_licence_id=row[1], usage_month=row[2], lendings_counted=row[3])
