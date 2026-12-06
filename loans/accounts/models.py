"""Records of member accounts: charge kinds, member charges, member payments, charge waivers, payment refunds."""
import re
from dataclasses import dataclass
from datetime import date

from loans.accounts.errors import AccountsInputError

_ID = re.compile(r"[A-Za-z0-9-]{1,24}")
_CODE = re.compile(r"[A-Z0-9-]+")
_TIME = re.compile(r"([01][0-9]|2[0-3]):[0-5][0-9]")

MEMBER_CHARGE_STATES = ('open', 'paid', 'waived', 'written_off',)


def _accounts_date_ok(value: object) -> bool:
    if not isinstance(value, str) or len(value) != 10:
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


@dataclass
class ChargeKind:
    """One row of accounts_charge_kinds."""

    id: str
    code: str
    label: str
    standard_pence: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise AccountsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.code, str) or not 1 <= len(self.code) <= 12 or not _CODE.fullmatch(self.code):
            raise AccountsInputError("code", "must be 1 to 12 capital letters, digits or dashes")
        if not isinstance(self.label, str) or not 1 <= len(self.label) <= 80:
            raise AccountsInputError("label", "must be 1 to 80 characters")
        if not isinstance(self.standard_pence, int) or isinstance(self.standard_pence, bool) or self.standard_pence < 0:
            raise AccountsInputError("standard_pence", "must be a whole number of pence, zero or more")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.code, self.label, self.standard_pence,)

    @classmethod
    def from_row(cls, row: tuple) -> "ChargeKind":
        """A record read back from the table."""
        return cls(id=row[0], code=row[1], label=row[2], standard_pence=row[3])


@dataclass
class MemberCharge:
    """One row of accounts_member_charges."""

    id: str
    member_id: str
    charge_kind_id: str
    amount_pence: int
    raised_on: str
    status: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise AccountsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.member_id, str) or not 1 <= len(self.member_id) <= 12 or not _CODE.fullmatch(self.member_id):
            raise AccountsInputError("member_id", "must be 1 to 12 capital letters, digits or dashes")
        if not isinstance(self.charge_kind_id, str) or not _ID.fullmatch(self.charge_kind_id):
            raise AccountsInputError("charge_kind_id", "must be the id of a charge kind")
        if not isinstance(self.amount_pence, int) or isinstance(self.amount_pence, bool) or self.amount_pence < 0:
            raise AccountsInputError("amount_pence", "must be a whole number of pence, zero or more")
        if not _accounts_date_ok(self.raised_on):
            raise AccountsInputError("raised_on", "must be a date written YYYY-MM-DD")
        if self.status not in MEMBER_CHARGE_STATES:
            raise AccountsInputError("status", "must be one of " + ", ".join(MEMBER_CHARGE_STATES))

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.member_id, self.charge_kind_id, self.amount_pence, self.raised_on, self.status,)

    @classmethod
    def from_row(cls, row: tuple) -> "MemberCharge":
        """A record read back from the table."""
        return cls(id=row[0], member_id=row[1], charge_kind_id=row[2], amount_pence=row[3], raised_on=row[4], status=row[5])


@dataclass
class MemberPayment:
    """One row of accounts_member_payments."""

    id: str
    member_id: str
    amount_pence: int
    paid_on: str
    method_code: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise AccountsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.member_id, str) or not 1 <= len(self.member_id) <= 12 or not _CODE.fullmatch(self.member_id):
            raise AccountsInputError("member_id", "must be 1 to 12 capital letters, digits or dashes")
        if not isinstance(self.amount_pence, int) or isinstance(self.amount_pence, bool) or self.amount_pence < 0:
            raise AccountsInputError("amount_pence", "must be a whole number of pence, zero or more")
        if not _accounts_date_ok(self.paid_on):
            raise AccountsInputError("paid_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.method_code, str) or not 1 <= len(self.method_code) <= 8 or not _CODE.fullmatch(self.method_code):
            raise AccountsInputError("method_code", "must be 1 to 8 capital letters, digits or dashes")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.member_id, self.amount_pence, self.paid_on, self.method_code,)

    @classmethod
    def from_row(cls, row: tuple) -> "MemberPayment":
        """A record read back from the table."""
        return cls(id=row[0], member_id=row[1], amount_pence=row[2], paid_on=row[3], method_code=row[4])


@dataclass
class ChargeWaiver:
    """One row of accounts_charge_waivers."""

    id: str
    member_charge_id: str
    reason_code: str
    approved_by_role: str
    waived_on: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise AccountsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.member_charge_id, str) or not _ID.fullmatch(self.member_charge_id):
            raise AccountsInputError("member_charge_id", "must be the id of a member charge")
        if not isinstance(self.reason_code, str) or not 1 <= len(self.reason_code) <= 12 or not _CODE.fullmatch(self.reason_code):
            raise AccountsInputError("reason_code", "must be 1 to 12 capital letters, digits or dashes")
        if not isinstance(self.approved_by_role, str) or not 1 <= len(self.approved_by_role) <= 12 or not _CODE.fullmatch(self.approved_by_role):
            raise AccountsInputError("approved_by_role", "must be 1 to 12 capital letters, digits or dashes")
        if not _accounts_date_ok(self.waived_on):
            raise AccountsInputError("waived_on", "must be a date written YYYY-MM-DD")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.member_charge_id, self.reason_code, self.approved_by_role, self.waived_on,)

    @classmethod
    def from_row(cls, row: tuple) -> "ChargeWaiver":
        """A record read back from the table."""
        return cls(id=row[0], member_charge_id=row[1], reason_code=row[2], approved_by_role=row[3], waived_on=row[4])


@dataclass
class PaymentRefund:
    """One row of accounts_payment_refunds."""

    id: str
    member_payment_id: str
    amount_pence: int
    refunded_on: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise AccountsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.member_payment_id, str) or not _ID.fullmatch(self.member_payment_id):
            raise AccountsInputError("member_payment_id", "must be the id of a member payment")
        if not isinstance(self.amount_pence, int) or isinstance(self.amount_pence, bool) or self.amount_pence < 0:
            raise AccountsInputError("amount_pence", "must be a whole number of pence, zero or more")
        if not _accounts_date_ok(self.refunded_on):
            raise AccountsInputError("refunded_on", "must be a date written YYYY-MM-DD")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.member_payment_id, self.amount_pence, self.refunded_on,)

    @classmethod
    def from_row(cls, row: tuple) -> "PaymentRefund":
        """A record read back from the table."""
        return cls(id=row[0], member_payment_id=row[1], amount_pence=row[2], refunded_on=row[3])
