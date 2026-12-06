"""Records of statistics: daily footfall, issue tallies, enquiry tallies, wifi session tallies, monthly returns."""
import re
from dataclasses import dataclass
from datetime import date

from loans.statistics.errors import StatisticsInputError

_ID = re.compile(r"[A-Za-z0-9-]{1,24}")
_CODE = re.compile(r"[A-Z0-9-]+")
_TIME = re.compile(r"([01][0-9]|2[0-3]):[0-5][0-9]")

MONTHLY_RETURN_STATES = ('draft', 'checked', 'submitted',)


def _statistics_date_ok(value: object) -> bool:
    if not isinstance(value, str) or len(value) != 10:
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


@dataclass
class DailyFootfall:
    """One row of statistics_daily_footfall."""

    id: str
    branch_id: str
    counted_on: str
    visitors: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise StatisticsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.branch_id, str) or not _ID.fullmatch(self.branch_id):
            raise StatisticsInputError("branch_id", "must be the id of a branch")
        if not _statistics_date_ok(self.counted_on):
            raise StatisticsInputError("counted_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.visitors, int) or isinstance(self.visitors, bool) or not 0 <= self.visitors <= 20000:
            raise StatisticsInputError("visitors", "must be a whole number from 0 to 20000")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.branch_id, self.counted_on, self.visitors,)

    @classmethod
    def from_row(cls, row: tuple) -> "DailyFootfall":
        """A record read back from the table."""
        return cls(id=row[0], branch_id=row[1], counted_on=row[2], visitors=row[3])


@dataclass
class IssueTally:
    """One row of statistics_issue_tallies."""

    id: str
    branch_id: str
    counted_on: str
    issues: int
    returns: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise StatisticsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.branch_id, str) or not _ID.fullmatch(self.branch_id):
            raise StatisticsInputError("branch_id", "must be the id of a branch")
        if not _statistics_date_ok(self.counted_on):
            raise StatisticsInputError("counted_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.issues, int) or isinstance(self.issues, bool) or not 0 <= self.issues <= 20000:
            raise StatisticsInputError("issues", "must be a whole number from 0 to 20000")
        if not isinstance(self.returns, int) or isinstance(self.returns, bool) or not 0 <= self.returns <= 20000:
            raise StatisticsInputError("returns", "must be a whole number from 0 to 20000")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.branch_id, self.counted_on, self.issues, self.returns,)

    @classmethod
    def from_row(cls, row: tuple) -> "IssueTally":
        """A record read back from the table."""
        return cls(id=row[0], branch_id=row[1], counted_on=row[2], issues=row[3], returns=row[4])


@dataclass
class EnquiryTally:
    """One row of statistics_enquiry_tallies."""

    id: str
    branch_id: str
    counted_on: str
    enquiries: int
    channel_code: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise StatisticsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.branch_id, str) or not _ID.fullmatch(self.branch_id):
            raise StatisticsInputError("branch_id", "must be the id of a branch")
        if not _statistics_date_ok(self.counted_on):
            raise StatisticsInputError("counted_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.enquiries, int) or isinstance(self.enquiries, bool) or not 0 <= self.enquiries <= 5000:
            raise StatisticsInputError("enquiries", "must be a whole number from 0 to 5000")
        if not isinstance(self.channel_code, str) or not 1 <= len(self.channel_code) <= 8 or not _CODE.fullmatch(self.channel_code):
            raise StatisticsInputError("channel_code", "must be 1 to 8 capital letters, digits or dashes")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.branch_id, self.counted_on, self.enquiries, self.channel_code,)

    @classmethod
    def from_row(cls, row: tuple) -> "EnquiryTally":
        """A record read back from the table."""
        return cls(id=row[0], branch_id=row[1], counted_on=row[2], enquiries=row[3], channel_code=row[4])


@dataclass
class WifiSessionTally:
    """One row of statistics_wifi_session_tallies."""

    id: str
    branch_id: str
    counted_on: str
    sessions: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise StatisticsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.branch_id, str) or not _ID.fullmatch(self.branch_id):
            raise StatisticsInputError("branch_id", "must be the id of a branch")
        if not _statistics_date_ok(self.counted_on):
            raise StatisticsInputError("counted_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.sessions, int) or isinstance(self.sessions, bool) or not 0 <= self.sessions <= 20000:
            raise StatisticsInputError("sessions", "must be a whole number from 0 to 20000")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.branch_id, self.counted_on, self.sessions,)

    @classmethod
    def from_row(cls, row: tuple) -> "WifiSessionTally":
        """A record read back from the table."""
        return cls(id=row[0], branch_id=row[1], counted_on=row[2], sessions=row[3])


@dataclass
class MonthlyReturn:
    """One row of statistics_monthly_returns."""

    id: str
    return_month: str
    prepared_on: str
    status: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise StatisticsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.return_month, str) or not 1 <= len(self.return_month) <= 7 or not _CODE.fullmatch(self.return_month):
            raise StatisticsInputError("return_month", "must be 1 to 7 capital letters, digits or dashes")
        if not _statistics_date_ok(self.prepared_on):
            raise StatisticsInputError("prepared_on", "must be a date written YYYY-MM-DD")
        if self.status not in MONTHLY_RETURN_STATES:
            raise StatisticsInputError("status", "must be one of " + ", ".join(MONTHLY_RETURN_STATES))

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.return_month, self.prepared_on, self.status,)

    @classmethod
    def from_row(cls, row: tuple) -> "MonthlyReturn":
        """A record read back from the table."""
        return cls(id=row[0], return_month=row[1], prepared_on=row[2], status=row[3])
