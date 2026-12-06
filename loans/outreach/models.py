"""Records of outreach: campaigns, outreach visits, leaflet runs, community partners, partner contact logs."""
import re
from dataclasses import dataclass
from datetime import date

from loans.outreach.errors import OutreachInputError

_ID = re.compile(r"[A-Za-z0-9-]{1,24}")
_CODE = re.compile(r"[A-Z0-9-]+")
_TIME = re.compile(r"([01][0-9]|2[0-3]):[0-5][0-9]")



def _outreach_date_ok(value: object) -> bool:
    if not isinstance(value, str) or len(value) != 10:
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


@dataclass
class Campaign:
    """One row of outreach_campaigns."""

    id: str
    code: str
    label: str
    starts_on: str
    ends_on: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise OutreachInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.code, str) or not 1 <= len(self.code) <= 12 or not _CODE.fullmatch(self.code):
            raise OutreachInputError("code", "must be 1 to 12 capital letters, digits or dashes")
        if not isinstance(self.label, str) or not 1 <= len(self.label) <= 120:
            raise OutreachInputError("label", "must be 1 to 120 characters")
        if not _outreach_date_ok(self.starts_on):
            raise OutreachInputError("starts_on", "must be a date written YYYY-MM-DD")
        if not _outreach_date_ok(self.ends_on):
            raise OutreachInputError("ends_on", "must be a date written YYYY-MM-DD")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.code, self.label, self.starts_on, self.ends_on,)

    @classmethod
    def from_row(cls, row: tuple) -> "Campaign":
        """A record read back from the table."""
        return cls(id=row[0], code=row[1], label=row[2], starts_on=row[3], ends_on=row[4])


@dataclass
class OutreachVisit:
    """One row of outreach_outreach_visits."""

    id: str
    campaign_id: str
    venue_label: str
    visited_on: str
    people_reached: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise OutreachInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.campaign_id, str) or not _ID.fullmatch(self.campaign_id):
            raise OutreachInputError("campaign_id", "must be the id of a campaign")
        if not isinstance(self.venue_label, str) or not 1 <= len(self.venue_label) <= 120:
            raise OutreachInputError("venue_label", "must be 1 to 120 characters")
        if not _outreach_date_ok(self.visited_on):
            raise OutreachInputError("visited_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.people_reached, int) or isinstance(self.people_reached, bool) or not 0 <= self.people_reached <= 5000:
            raise OutreachInputError("people_reached", "must be a whole number from 0 to 5000")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.campaign_id, self.venue_label, self.visited_on, self.people_reached,)

    @classmethod
    def from_row(cls, row: tuple) -> "OutreachVisit":
        """A record read back from the table."""
        return cls(id=row[0], campaign_id=row[1], venue_label=row[2], visited_on=row[3], people_reached=row[4])


@dataclass
class LeafletRun:
    """One row of outreach_leaflet_runs."""

    id: str
    campaign_id: str
    printed_on: str
    copies: int

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise OutreachInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.campaign_id, str) or not _ID.fullmatch(self.campaign_id):
            raise OutreachInputError("campaign_id", "must be the id of a campaign")
        if not _outreach_date_ok(self.printed_on):
            raise OutreachInputError("printed_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.copies, int) or isinstance(self.copies, bool) or not 1 <= self.copies <= 20000:
            raise OutreachInputError("copies", "must be a whole number from 1 to 20000")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.campaign_id, self.printed_on, self.copies,)

    @classmethod
    def from_row(cls, row: tuple) -> "LeafletRun":
        """A record read back from the table."""
        return cls(id=row[0], campaign_id=row[1], printed_on=row[2], copies=row[3])


@dataclass
class CommunityPartner:
    """One row of outreach_community_partners."""

    id: str
    name: str
    kind_code: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise OutreachInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.name, str) or not 1 <= len(self.name) <= 120:
            raise OutreachInputError("name", "must be 1 to 120 characters")
        if not isinstance(self.kind_code, str) or not 1 <= len(self.kind_code) <= 12 or not _CODE.fullmatch(self.kind_code):
            raise OutreachInputError("kind_code", "must be 1 to 12 capital letters, digits or dashes")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.name, self.kind_code,)

    @classmethod
    def from_row(cls, row: tuple) -> "CommunityPartner":
        """A record read back from the table."""
        return cls(id=row[0], name=row[1], kind_code=row[2])


@dataclass
class PartnerContactLog:
    """One row of outreach_partner_contact_logs."""

    id: str
    community_partner_id: str
    contacted_on: str
    channel_code: str

    def check(self) -> None:
        """Refuse any field outside what the record allows."""
        if not isinstance(self.id, str) or not _ID.fullmatch(self.id):
            raise OutreachInputError("id", "must be 1 to 24 letters, digits or dashes")
        if not isinstance(self.community_partner_id, str) or not _ID.fullmatch(self.community_partner_id):
            raise OutreachInputError("community_partner_id", "must be the id of a community partner")
        if not _outreach_date_ok(self.contacted_on):
            raise OutreachInputError("contacted_on", "must be a date written YYYY-MM-DD")
        if not isinstance(self.channel_code, str) or not 1 <= len(self.channel_code) <= 8 or not _CODE.fullmatch(self.channel_code):
            raise OutreachInputError("channel_code", "must be 1 to 8 capital letters, digits or dashes")

    def as_row(self) -> tuple:
        """The values in the column order of the table."""
        return (self.id, self.community_partner_id, self.contacted_on, self.channel_code,)

    @classmethod
    def from_row(cls, row: tuple) -> "PartnerContactLog":
        """A record read back from the table."""
        return cls(id=row[0], community_partner_id=row[1], contacted_on=row[2], channel_code=row[3])
