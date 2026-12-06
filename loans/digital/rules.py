"""Rules of digital lending; the reason for each value is in docs/domains/digital.md."""
from datetime import date

from loans.digital.errors import DigitalRuleBroken
from loans.digital.models import DigitalLending

MAX_DIGITAL_LENDING_DAYS = 21
MAX_DEVICES_PER_MEMBER = 6
MAX_WAITLIST_PER_LICENCE = 200


def check_max_digital_lending_days(digital_lending: DigitalLending) -> None:
    """ends_on must fall on or after started_on and at most MAX_DIGITAL_LENDING_DAYS days later."""
    span = (date.fromisoformat(digital_lending.ends_on) - date.fromisoformat(digital_lending.started_on)).days
    if span < 0:
        raise DigitalRuleBroken("MAX_DIGITAL_LENDING_DAYS", "ends_on is before started_on")
    if span > MAX_DIGITAL_LENDING_DAYS:
        raise DigitalRuleBroken("MAX_DIGITAL_LENDING_DAYS", f"at most {MAX_DIGITAL_LENDING_DAYS} days from started_on to ends_on")


def check_max_devices_per_member(already: int) -> None:
    """At most MAX_DEVICES_PER_MEMBER reader device records may share one member_id."""
    if already >= MAX_DEVICES_PER_MEMBER:
        raise DigitalRuleBroken("MAX_DEVICES_PER_MEMBER", f"at most {MAX_DEVICES_PER_MEMBER} per member_id")


def check_max_waitlist_per_licence(already: int) -> None:
    """At most MAX_WAITLIST_PER_LICENCE licence waitlist records may share one digital_licence_id."""
    if already >= MAX_WAITLIST_PER_LICENCE:
        raise DigitalRuleBroken("MAX_WAITLIST_PER_LICENCE", f"at most {MAX_WAITLIST_PER_LICENCE} per digital_licence_id")
