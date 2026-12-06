"""Records of inter-library lending: partner libraries, lending requests, outbound parcels, inbound parcels, partner invoices."""
import re
from dataclasses import dataclass
from datetime import date

from loans.interlending.errors import InterlendingInputError

_ID = re.compile(r"[A-Za-z0-9-]{1,24}")
_CODE = re.compile(r"[A-Z0-9-]+")
_TIME = re.compile(r"([01][0-9]|2[0-3]):[0-5][0-9]")

LENDING_REQUEST_STATES = ('requested', 'accepted', 'declined', 'lapsed', 'returned',)


def _interlending_date_ok(value: object) -> bool:
    if not isinstance(value, str) or len(value) != 10:
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


@dataclass
class PartnerLibrary:
    """One row of interlending_partner_libraries."""

    id: str
    code: str
    name: str
    network_code: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise InterlendingInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.code, str) or not 1 <= len(self.code) <= 8 or not _CODE.fullmatch(self.code):
            raise InterlendingInputError("code", "must be 1 to 8 capital letters, digits or dashes")
        if not isinstance(self.name, str) or not 1 <= len(self.name) <= 120:
            raise InterlendingInputError("name", "must be 1 to 120 characters")
        if not isinstance(self.network_code, str) or not 1 <= len(self.network_code) <= 8 or not _CODE.fullmatch(self.network_code):
            raise InterlendingInputError("network_code", "must be 1 to 8 capital letters, digits or dashes")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.code, self.name, self.network_code,)

    @classmethod
    def from_row(cls, row: tuple) -> "PartnerLibrary":
        """A record read back from the table."""
        return cls(id=row[0], code=row[1], name=row[2], network_code=row[3])


@dataclass
class LendingRequest:
    """One row of interlending_lending_requests."""

    id: str
    partner_library_id: str
    edition_id: str
    member_id: str
    requested_on: str
    status: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise InterlendingInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.partner_library_id, str) or not _ID.fullmatch(self.partner_library_id):
            raise InterlendingInputError("partner_library_id", "must be the id of a partner library")
        if not isinstance(self.edition_id, str) or not _ID.fullmatch(self.edition_id):
            raise InterlendingInputError("edition_id", "must be the id of a edition")
        if not isinstance(self.member_id, str) or not 1 <= len(self.member_id) <= 12 or not _CODE.fullmatch(self.member_id):
            raise InterlendingInputError("member_id", "must be 1 to 12 capital letters, digits or dashes")
        if not _interlending_date_ok(self.requested_on):
            raise InterlendingInputError("requested_on", "must be a date written YYYY-MM-DD")
        if self.status not in LENDING_REQUEST_STATES:
            raise InterlendingInputError("status", "must be one of " + ", ".join(LENDING_REQUEST_STATES))

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.partner_library_id, self.edition_id, self.member_id, self.requested_on, self.status,)

    @classmethod
    def from_row(cls, row: tuple) -> "LendingRequest":
        """A record read back from the table."""
        return cls(id=row[0], partner_library_id=row[1], edition_id=row[2], member_id=row[3], requested_on=row[4], status=row[5])


@dataclass
class OutboundParcel:
    """One row of interlending_outbound_parcels."""

    id: str
    lending_request_id: str
    sent_on: str
    carrier_code: str
    carrier_ref: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise InterlendingInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.lending_request_id, str) or not _ID.fullmatch(self.lending_request_id):
            raise InterlendingInputError("lending_request_id", "must be the id of a lending request")
        if not _interlending_date_ok(self.sent_on):
            raise InterlendingInputError("sent_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.carrier_code, str) or not 1 <= len(self.carrier_code) <= 8 or not _CODE.fullmatch(self.carrier_code):
            raise InterlendingInputError("carrier_code", "must be 1 to 8 capital letters, digits or dashes")
        if not isinstance(self.carrier_ref, str) or not 1 <= len(self.carrier_ref) <= 24 or not _CODE.fullmatch(self.carrier_ref):
            raise InterlendingInputError("carrier_ref", "must be 1 to 24 capital letters, digits or dashes")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.lending_request_id, self.sent_on, self.carrier_code, self.carrier_ref,)

    @classmethod
    def from_row(cls, row: tuple) -> "OutboundParcel":
        """A record read back from the table."""
        return cls(id=row[0], lending_request_id=row[1], sent_on=row[2], carrier_code=row[3], carrier_ref=row[4])


@dataclass
class InboundParcel:
    """One row of interlending_inbound_parcels."""

    id: str
    lending_request_id: str
    received_on: str
    carrier_code: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise InterlendingInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.lending_request_id, str) or not _ID.fullmatch(self.lending_request_id):
            raise InterlendingInputError("lending_request_id", "must be the id of a lending request")
        if not _interlending_date_ok(self.received_on):
            raise InterlendingInputError("received_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.carrier_code, str) or not 1 <= len(self.carrier_code) <= 8 or not _CODE.fullmatch(self.carrier_code):
            raise InterlendingInputError("carrier_code", "must be 1 to 8 capital letters, digits or dashes")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.lending_request_id, self.received_on, self.carrier_code,)

    @classmethod
    def from_row(cls, row: tuple) -> "InboundParcel":
        """A record read back from the table."""
        return cls(id=row[0], lending_request_id=row[1], received_on=row[2], carrier_code=row[3])


@dataclass
class PartnerInvoice:
    """One row of interlending_partner_invoices."""

    id: str
    partner_library_id: str
    invoice_ref: str
    invoiced_on: str
    amount_pence: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise InterlendingInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.partner_library_id, str) or not _ID.fullmatch(self.partner_library_id):
            raise InterlendingInputError("partner_library_id", "must be the id of a partner library")
        if not isinstance(self.invoice_ref, str) or not 1 <= len(self.invoice_ref) <= 20 or not _CODE.fullmatch(self.invoice_ref):
            raise InterlendingInputError("invoice_ref", "must be 1 to 20 capital letters, digits or dashes")
        if not _interlending_date_ok(self.invoiced_on):
            raise InterlendingInputError("invoiced_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.amount_pence, int) or isinstance(self.amount_pence, bool) or self.amount_pence < 0:
            raise InterlendingInputError("amount_pence", "must be a whole number of pence, zero or more")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.partner_library_id, self.invoice_ref, self.invoiced_on, self.amount_pence,)

    @classmethod
    def from_row(cls, row: tuple) -> "PartnerInvoice":
        """A record read back from the table."""
        return cls(id=row[0], partner_library_id=row[1], invoice_ref=row[2], invoiced_on=row[3], amount_pence=row[4])
