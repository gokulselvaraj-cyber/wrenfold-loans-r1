"""Rules of volunteers; the reason for each value is in docs/domains/volunteers.md."""

from loans.volunteers.errors import VolunteersRuleBroken
from loans.volunteers.models import VolunteerShift

MAX_VOLUNTEER_SHIFT_HOURS = 4
MAX_SIGNUPS_PER_SHIFT = 6


def check_max_volunteer_shift_hours(volunteer_shift: VolunteerShift) -> None:
    """hours must be at most MAX_VOLUNTEER_SHIFT_HOURS."""
    if volunteer_shift.hours > MAX_VOLUNTEER_SHIFT_HOURS:
        raise VolunteersRuleBroken("MAX_VOLUNTEER_SHIFT_HOURS", f"hours must be at most {MAX_VOLUNTEER_SHIFT_HOURS}")


def check_max_signups_per_shift(already: int) -> None:
    """At most MAX_SIGNUPS_PER_SHIFT shift signup records may share one volunteer_shift_id."""
    if already >= MAX_SIGNUPS_PER_SHIFT:
        raise VolunteersRuleBroken("MAX_SIGNUPS_PER_SHIFT", f"at most {MAX_SIGNUPS_PER_SHIFT} per volunteer_shift_id")
