"""Rules of membership; the reason for each value is in docs/domains/membership.md."""
from datetime import date

from loans.membership.errors import MembershipRuleBroken
from loans.membership.models import Membership

MAX_ACTIVE_CARDS_PER_MEMBERSHIP = 2
MAX_MEMBERSHIP_TERM_DAYS = 1096
MEMBERSHIP_LAPSE_GRACE_DAYS = 30

MEMBERSHIP_MOVES = {
    'active': ('suspended', 'lapsed', 'closed'),
    'suspended': ('active', 'closed'),
    'lapsed': ('active', 'closed'),
    'closed': (),
}

LIBRARY_CARD_MOVES = {
    'issued': ('reported_lost', 'cancelled'),
    'reported_lost': ('cancelled',),
    'cancelled': (),
}


def check_max_active_cards_per_membership(already: int) -> None:
    """At most MAX_ACTIVE_CARDS_PER_MEMBERSHIP library card records may share one membership_id."""
    if already >= MAX_ACTIVE_CARDS_PER_MEMBERSHIP:
        raise MembershipRuleBroken("MAX_ACTIVE_CARDS_PER_MEMBERSHIP", f"at most {MAX_ACTIVE_CARDS_PER_MEMBERSHIP} per membership_id")


def check_max_membership_term_days(membership: Membership) -> None:
    """expires_on must fall on or after started_on and at most MAX_MEMBERSHIP_TERM_DAYS days later."""
    span = (date.fromisoformat(membership.expires_on) - date.fromisoformat(membership.started_on)).days
    if span < 0:
        raise MembershipRuleBroken("MAX_MEMBERSHIP_TERM_DAYS", "expires_on is before started_on")
    if span > MAX_MEMBERSHIP_TERM_DAYS:
        raise MembershipRuleBroken("MAX_MEMBERSHIP_TERM_DAYS", f"at most {MAX_MEMBERSHIP_TERM_DAYS} days from started_on to expires_on")


def is_past_membership_lapse_grace_days(membership: Membership, today: date) -> bool:
    """True once expires_on is more than MEMBERSHIP_LAPSE_GRACE_DAYS days before today."""
    return (today - date.fromisoformat(membership.expires_on)).days > MEMBERSHIP_LAPSE_GRACE_DAYS


def check_membership_move(current: str, wanted: str) -> None:
    """A membership moves only along MEMBERSHIP_MOVES."""
    if wanted not in MEMBERSHIP_MOVES.get(current, ()):
        raise MembershipRuleBroken("MEMBERSHIP_MOVES", f"cannot move from {current} to {wanted}")


def check_library_card_move(current: str, wanted: str) -> None:
    """A library card moves only along LIBRARY_CARD_MOVES."""
    if wanted not in LIBRARY_CARD_MOVES.get(current, ()):
        raise MembershipRuleBroken("LIBRARY_CARD_MOVES", f"cannot move from {current} to {wanted}")
