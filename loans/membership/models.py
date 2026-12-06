"""Records of membership: member categories, memberships, library cards, guardian links, contact preferences."""
import re
from dataclasses import dataclass
from datetime import date

from loans.membership.errors import MembershipInputError

_ID = re.compile(r"[A-Za-z0-9-]{1,24}")
_CODE = re.compile(r"[A-Z0-9-]+")
_TIME = re.compile(r"([01][0-9]|2[0-3]):[0-5][0-9]")

MEMBERSHIP_STATES = ('active', 'suspended', 'lapsed', 'closed',)
LIBRARY_CARD_STATES = ('issued', 'reported_lost', 'cancelled',)


def _membership_date_ok(value: object) -> bool:
    if not isinstance(value, str) or len(value) != 10:
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


@dataclass
class MemberCategory:
    """One row of membership_member_categories."""

    id: str
    code: str
    label: str
    item_allowance: int
    minimum_age: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise MembershipInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.code, str) or not 1 <= len(self.code) <= 8 or not _CODE.fullmatch(self.code):
            raise MembershipInputError("code", "must be 1 to 8 capital letters, digits or dashes")
        if not isinstance(self.label, str) or not 1 <= len(self.label) <= 60:
            raise MembershipInputError("label", "must be 1 to 60 characters")
        if not isinstance(self.item_allowance, int) or isinstance(self.item_allowance, bool) or not 1 <= self.item_allowance <= 60:
            raise MembershipInputError("item_allowance", "must be a whole number from 1 to 60")
        if not isinstance(self.minimum_age, int) or isinstance(self.minimum_age, bool) or not 0 <= self.minimum_age <= 120:
            raise MembershipInputError("minimum_age", "must be a whole number from 0 to 120")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.code, self.label, self.item_allowance, self.minimum_age,)

    @classmethod
    def from_row(cls, row: tuple) -> "MemberCategory":
        """A record read back from the table."""
        return cls(id=row[0], code=row[1], label=row[2], item_allowance=row[3], minimum_age=row[4])


@dataclass
class Membership:
    """One row of membership_memberships."""

    id: str
    member_id: str
    category_id: str
    home_branch: str
    started_on: str
    expires_on: str
    status: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise MembershipInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.member_id, str) or not 1 <= len(self.member_id) <= 12 or not _CODE.fullmatch(self.member_id):
            raise MembershipInputError("member_id", "must be 1 to 12 capital letters, digits or dashes")
        if not isinstance(self.category_id, str) or not _ID.fullmatch(self.category_id):
            raise MembershipInputError("category_id", "must be the id of a member category")
        if not isinstance(self.home_branch, str) or not 1 <= len(self.home_branch) <= 8 or not _CODE.fullmatch(self.home_branch):
            raise MembershipInputError("home_branch", "must be 1 to 8 capital letters, digits or dashes")
        if not _membership_date_ok(self.started_on):
            raise MembershipInputError("started_on", "must be a date written YYYY-MM-DD")
        if not _membership_date_ok(self.expires_on):
            raise MembershipInputError("expires_on", "must be a date written YYYY-MM-DD")
        if self.status not in MEMBERSHIP_STATES:
            raise MembershipInputError("status", "must be one of " + ", ".join(MEMBERSHIP_STATES))

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.member_id, self.category_id, self.home_branch, self.started_on, self.expires_on, self.status,)

    @classmethod
    def from_row(cls, row: tuple) -> "Membership":
        """A record read back from the table."""
        return cls(id=row[0], member_id=row[1], category_id=row[2], home_branch=row[3], started_on=row[4], expires_on=row[5], status=row[6])


@dataclass
class LibraryCard:
    """One row of membership_library_cards."""

    id: str
    membership_id: str
    barcode: str
    issued_on: str
    status: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise MembershipInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.membership_id, str) or not _ID.fullmatch(self.membership_id):
            raise MembershipInputError("membership_id", "must be the id of a membership")
        if not isinstance(self.barcode, str) or not 1 <= len(self.barcode) <= 14 or not _CODE.fullmatch(self.barcode):
            raise MembershipInputError("barcode", "must be 1 to 14 capital letters, digits or dashes")
        if not _membership_date_ok(self.issued_on):
            raise MembershipInputError("issued_on", "must be a date written YYYY-MM-DD")
        if self.status not in LIBRARY_CARD_STATES:
            raise MembershipInputError("status", "must be one of " + ", ".join(LIBRARY_CARD_STATES))

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.membership_id, self.barcode, self.issued_on, self.status,)

    @classmethod
    def from_row(cls, row: tuple) -> "LibraryCard":
        """A record read back from the table."""
        return cls(id=row[0], membership_id=row[1], barcode=row[2], issued_on=row[3], status=row[4])


@dataclass
class GuardianLink:
    """One row of membership_guardian_links."""

    id: str
    membership_id: str
    guardian_member_id: str
    relation_code: str
    linked_on: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise MembershipInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.membership_id, str) or not _ID.fullmatch(self.membership_id):
            raise MembershipInputError("membership_id", "must be the id of a membership")
        if not isinstance(self.guardian_member_id, str) or not 1 <= len(self.guardian_member_id) <= 12 or not _CODE.fullmatch(self.guardian_member_id):
            raise MembershipInputError("guardian_member_id", "must be 1 to 12 capital letters, digits or dashes")
        if not isinstance(self.relation_code, str) or not 1 <= len(self.relation_code) <= 8 or not _CODE.fullmatch(self.relation_code):
            raise MembershipInputError("relation_code", "must be 1 to 8 capital letters, digits or dashes")
        if not _membership_date_ok(self.linked_on):
            raise MembershipInputError("linked_on", "must be a date written YYYY-MM-DD")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.membership_id, self.guardian_member_id, self.relation_code, self.linked_on,)

    @classmethod
    def from_row(cls, row: tuple) -> "GuardianLink":
        """A record read back from the table."""
        return cls(id=row[0], membership_id=row[1], guardian_member_id=row[2], relation_code=row[3], linked_on=row[4])


@dataclass
class ContactPreference:
    """One row of membership_contact_preferences."""

    id: str
    membership_id: str
    channel_code: str
    language_code: str
    opted_in: bool

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise MembershipInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.membership_id, str) or not _ID.fullmatch(self.membership_id):
            raise MembershipInputError("membership_id", "must be the id of a membership")
        if not isinstance(self.channel_code, str) or not 1 <= len(self.channel_code) <= 8 or not _CODE.fullmatch(self.channel_code):
            raise MembershipInputError("channel_code", "must be 1 to 8 capital letters, digits or dashes")
        if not isinstance(self.language_code, str) or not 1 <= len(self.language_code) <= 3 or not _CODE.fullmatch(self.language_code):
            raise MembershipInputError("language_code", "must be 1 to 3 capital letters, digits or dashes")
        if not isinstance(self.opted_in, bool):
            raise MembershipInputError("opted_in", "must be true or false")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.membership_id, self.channel_code, self.language_code, self.opted_in,)

    @classmethod
    def from_row(cls, row: tuple) -> "ContactPreference":
        """A record read back from the table."""
        return cls(id=row[0], membership_id=row[1], channel_code=row[2], language_code=row[3], opted_in=row[4])
