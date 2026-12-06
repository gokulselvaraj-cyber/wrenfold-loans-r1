"""Rules of programmes; the reason for each value is in docs/domains/programmes.md."""
from datetime import date

from loans.programmes.errors import ProgrammesRuleBroken
from loans.programmes.models import Programme

MAX_BOOKINGS_PER_SESSION = 60
MAX_PROGRAMME_DAYS = 120

PROGRAMME_BOOKING_MOVES = {
    'booked': ('attended', 'cancelled', 'no_show'),
    'attended': (),
    'cancelled': (),
    'no_show': (),
}


def check_max_bookings_per_session(already: int) -> None:
    """At most MAX_BOOKINGS_PER_SESSION programme booking records may share one programme_session_id."""
    if already >= MAX_BOOKINGS_PER_SESSION:
        raise ProgrammesRuleBroken("MAX_BOOKINGS_PER_SESSION", f"at most {MAX_BOOKINGS_PER_SESSION} per programme_session_id")


def check_max_programme_days(programme: Programme) -> None:
    """ends_on must fall on or after starts_on and at most MAX_PROGRAMME_DAYS days later."""
    span = (date.fromisoformat(programme.ends_on) - date.fromisoformat(programme.starts_on)).days
    if span < 0:
        raise ProgrammesRuleBroken("MAX_PROGRAMME_DAYS", "ends_on is before starts_on")
    if span > MAX_PROGRAMME_DAYS:
        raise ProgrammesRuleBroken("MAX_PROGRAMME_DAYS", f"at most {MAX_PROGRAMME_DAYS} days from starts_on to ends_on")


def check_programme_booking_move(current: str, wanted: str) -> None:
    """A programme booking moves only along PROGRAMME_BOOKING_MOVES."""
    if wanted not in PROGRAMME_BOOKING_MOVES.get(current, ()):
        raise ProgrammesRuleBroken("PROGRAMME_BOOKING_MOVES", f"cannot move from {current} to {wanted}")
