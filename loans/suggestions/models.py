"""Records of stock suggestions: purchase suggestions, suggestion votes, suggestion reviews, suggestion replies."""
import re
from dataclasses import dataclass
from datetime import date

from loans.suggestions.errors import SuggestionsInputError

_ID = re.compile(r"[A-Za-z0-9-]{1,24}")
_CODE = re.compile(r"[A-Z0-9-]+")
_TIME = re.compile(r"([01][0-9]|2[0-3]):[0-5][0-9]")

PURCHASE_SUGGESTION_STATES = ('new', 'reviewed', 'bought', 'declined',)


def _suggestions_date_ok(value: object) -> bool:
    if not isinstance(value, str) or len(value) != 10:
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


@dataclass
class PurchaseSuggestion:
    """One row of suggestions_purchase_suggestions."""

    id: str
    member_id: str
    title_text: str
    suggested_on: str
    status: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise SuggestionsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.member_id, str) or not 1 <= len(self.member_id) <= 12 or not _CODE.fullmatch(self.member_id):
            raise SuggestionsInputError("member_id", "must be 1 to 12 capital letters, digits or dashes")
        if not isinstance(self.title_text, str) or not 1 <= len(self.title_text) <= 200:
            raise SuggestionsInputError("title_text", "must be 1 to 200 characters")
        if not _suggestions_date_ok(self.suggested_on):
            raise SuggestionsInputError("suggested_on", "must be a date written YYYY-MM-DD")
        if self.status not in PURCHASE_SUGGESTION_STATES:
            raise SuggestionsInputError("status", "must be one of " + ", ".join(PURCHASE_SUGGESTION_STATES))

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.member_id, self.title_text, self.suggested_on, self.status,)

    @classmethod
    def from_row(cls, row: tuple) -> "PurchaseSuggestion":
        """A record read back from the table."""
        return cls(id=row[0], member_id=row[1], title_text=row[2], suggested_on=row[3], status=row[4])


@dataclass
class SuggestionVote:
    """One row of suggestions_suggestion_votes."""

    id: str
    purchase_suggestion_id: str
    member_id: str
    voted_on: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise SuggestionsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.purchase_suggestion_id, str) or not _ID.fullmatch(self.purchase_suggestion_id):
            raise SuggestionsInputError("purchase_suggestion_id", "must be the id of a purchase suggestion")
        if not isinstance(self.member_id, str) or not 1 <= len(self.member_id) <= 12 or not _CODE.fullmatch(self.member_id):
            raise SuggestionsInputError("member_id", "must be 1 to 12 capital letters, digits or dashes")
        if not _suggestions_date_ok(self.voted_on):
            raise SuggestionsInputError("voted_on", "must be a date written YYYY-MM-DD")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.purchase_suggestion_id, self.member_id, self.voted_on,)

    @classmethod
    def from_row(cls, row: tuple) -> "SuggestionVote":
        """A record read back from the table."""
        return cls(id=row[0], purchase_suggestion_id=row[1], member_id=row[2], voted_on=row[3])


@dataclass
class SuggestionReview:
    """One row of suggestions_suggestion_reviews."""

    id: str
    purchase_suggestion_id: str
    reviewed_on: str
    decision_code: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise SuggestionsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.purchase_suggestion_id, str) or not _ID.fullmatch(self.purchase_suggestion_id):
            raise SuggestionsInputError("purchase_suggestion_id", "must be the id of a purchase suggestion")
        if not _suggestions_date_ok(self.reviewed_on):
            raise SuggestionsInputError("reviewed_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.decision_code, str) or not 1 <= len(self.decision_code) <= 12 or not _CODE.fullmatch(self.decision_code):
            raise SuggestionsInputError("decision_code", "must be 1 to 12 capital letters, digits or dashes")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.purchase_suggestion_id, self.reviewed_on, self.decision_code,)

    @classmethod
    def from_row(cls, row: tuple) -> "SuggestionReview":
        """A record read back from the table."""
        return cls(id=row[0], purchase_suggestion_id=row[1], reviewed_on=row[2], decision_code=row[3])


@dataclass
class SuggestionReply:
    """One row of suggestions_suggestion_replies."""

    id: str
    purchase_suggestion_id: str
    sent_on: str
    channel_code: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise SuggestionsInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.purchase_suggestion_id, str) or not _ID.fullmatch(self.purchase_suggestion_id):
            raise SuggestionsInputError("purchase_suggestion_id", "must be the id of a purchase suggestion")
        if not _suggestions_date_ok(self.sent_on):
            raise SuggestionsInputError("sent_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.channel_code, str) or not 1 <= len(self.channel_code) <= 8 or not _CODE.fullmatch(self.channel_code):
            raise SuggestionsInputError("channel_code", "must be 1 to 8 capital letters, digits or dashes")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.purchase_suggestion_id, self.sent_on, self.channel_code,)

    @classmethod
    def from_row(cls, row: tuple) -> "SuggestionReply":
        """A record read back from the table."""
        return cls(id=row[0], purchase_suggestion_id=row[1], sent_on=row[2], channel_code=row[3])
