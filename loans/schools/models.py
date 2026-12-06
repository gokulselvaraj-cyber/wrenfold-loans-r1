"""Records of schools library service: school accounts, exchange rounds, topic boxes, topic box items, school visits."""
import re
from dataclasses import dataclass
from datetime import date

from loans.schools.errors import SchoolsInputError

_ID = re.compile(r"[A-Za-z0-9-]{1,24}")
_CODE = re.compile(r"[A-Z0-9-]+")
_TIME = re.compile(r"([01][0-9]|2[0-3]):[0-5][0-9]")

TOPIC_BOX_STATES = ('packing', 'with_school', 'back',)


def _schools_date_ok(value: object) -> bool:
    if not isinstance(value, str) or len(value) != 10:
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


@dataclass
class SchoolAccount:
    """One row of schools_school_accounts."""

    id: str
    school_code: str
    name: str
    pupils: int
    subscribed_until: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise SchoolsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.school_code, str) or not 1 <= len(self.school_code) <= 8 or not _CODE.fullmatch(self.school_code):
            raise SchoolsInputError("school_code", "must be 1 to 8 capital letters, digits or dashes")
        if not isinstance(self.name, str) or not 1 <= len(self.name) <= 120:
            raise SchoolsInputError("name", "must be 1 to 120 characters")
        if not isinstance(self.pupils, int) or isinstance(self.pupils, bool) or not 1 <= self.pupils <= 3000:
            raise SchoolsInputError("pupils", "must be a whole number from 1 to 3000")
        if not _schools_date_ok(self.subscribed_until):
            raise SchoolsInputError("subscribed_until", "must be a date written YYYY-MM-DD")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.school_code, self.name, self.pupils, self.subscribed_until,)

    @classmethod
    def from_row(cls, row: tuple) -> "SchoolAccount":
        """A record read back from the table."""
        return cls(id=row[0], school_code=row[1], name=row[2], pupils=row[3], subscribed_until=row[4])


@dataclass
class ExchangeRound:
    """One row of schools_exchange_rounds."""

    id: str
    term_code: str
    starts_on: str
    ends_on: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise SchoolsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.term_code, str) or not 1 <= len(self.term_code) <= 8 or not _CODE.fullmatch(self.term_code):
            raise SchoolsInputError("term_code", "must be 1 to 8 capital letters, digits or dashes")
        if not _schools_date_ok(self.starts_on):
            raise SchoolsInputError("starts_on", "must be a date written YYYY-MM-DD")
        if not _schools_date_ok(self.ends_on):
            raise SchoolsInputError("ends_on", "must be a date written YYYY-MM-DD")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.term_code, self.starts_on, self.ends_on,)

    @classmethod
    def from_row(cls, row: tuple) -> "ExchangeRound":
        """A record read back from the table."""
        return cls(id=row[0], term_code=row[1], starts_on=row[2], ends_on=row[3])


@dataclass
class TopicBox:
    """One row of schools_topic_boxes."""

    id: str
    school_account_id: str
    exchange_round_id: str
    topic_code: str
    status: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise SchoolsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.school_account_id, str) or not _ID.fullmatch(self.school_account_id):
            raise SchoolsInputError("school_account_id", "must be the id of a school account")
        if not isinstance(self.exchange_round_id, str) or not _ID.fullmatch(self.exchange_round_id):
            raise SchoolsInputError("exchange_round_id", "must be the id of a exchange round")
        if not isinstance(self.topic_code, str) or not 1 <= len(self.topic_code) <= 12 or not _CODE.fullmatch(self.topic_code):
            raise SchoolsInputError("topic_code", "must be 1 to 12 capital letters, digits or dashes")
        if self.status not in TOPIC_BOX_STATES:
            raise SchoolsInputError("status", "must be one of " + ", ".join(TOPIC_BOX_STATES))

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.school_account_id, self.exchange_round_id, self.topic_code, self.status,)

    @classmethod
    def from_row(cls, row: tuple) -> "TopicBox":
        """A record read back from the table."""
        return cls(id=row[0], school_account_id=row[1], exchange_round_id=row[2], topic_code=row[3], status=row[4])


@dataclass
class TopicBoxItem:
    """One row of schools_topic_box_items."""

    id: str
    topic_box_id: str
    copy_id: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise SchoolsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.topic_box_id, str) or not _ID.fullmatch(self.topic_box_id):
            raise SchoolsInputError("topic_box_id", "must be the id of a topic box")
        if not isinstance(self.copy_id, str) or not _ID.fullmatch(self.copy_id):
            raise SchoolsInputError("copy_id", "must be the id of a copy")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.topic_box_id, self.copy_id,)

    @classmethod
    def from_row(cls, row: tuple) -> "TopicBoxItem":
        """A record read back from the table."""
        return cls(id=row[0], topic_box_id=row[1], copy_id=row[2])


@dataclass
class SchoolVisit:
    """One row of schools_school_visits."""

    id: str
    school_account_id: str
    visit_date: str
    classes_seen: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise SchoolsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.school_account_id, str) or not _ID.fullmatch(self.school_account_id):
            raise SchoolsInputError("school_account_id", "must be the id of a school account")
        if not _schools_date_ok(self.visit_date):
            raise SchoolsInputError("visit_date", "must be a date written YYYY-MM-DD")
        if not isinstance(self.classes_seen, int) or isinstance(self.classes_seen, bool) or not 1 <= self.classes_seen <= 30:
            raise SchoolsInputError("classes_seen", "must be a whole number from 1 to 30")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.school_account_id, self.visit_date, self.classes_seen,)

    @classmethod
    def from_row(cls, row: tuple) -> "SchoolVisit":
        """A record read back from the table."""
        return cls(id=row[0], school_account_id=row[1], visit_date=row[2], classes_seen=row[3])
