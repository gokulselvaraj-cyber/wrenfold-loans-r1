"""Rules of home library service; the reason for each value is in docs/domains/homeservice.md."""

from loans.homeservice.errors import HomeserviceRuleBroken
from loans.homeservice.models import DriverShift, HomeReaderProfile

MAX_ITEMS_PER_HOME_VISIT = 12
MAX_STOPS_PER_DRIVER_SHIFT = 25

HOME_VISIT_MOVES = {
    'planned': ('made', 'missed'),
    'made': (),
    'missed': (),
}


def check_max_items_per_home_visit(home_reader_profile: HomeReaderProfile) -> None:
    """items_per_visit must be at most MAX_ITEMS_PER_HOME_VISIT."""
    if home_reader_profile.items_per_visit > MAX_ITEMS_PER_HOME_VISIT:
        raise HomeserviceRuleBroken("MAX_ITEMS_PER_HOME_VISIT", f"items_per_visit must be at most {MAX_ITEMS_PER_HOME_VISIT}")


def check_max_stops_per_driver_shift(driver_shift: DriverShift) -> None:
    """stops_planned must be at most MAX_STOPS_PER_DRIVER_SHIFT."""
    if driver_shift.stops_planned > MAX_STOPS_PER_DRIVER_SHIFT:
        raise HomeserviceRuleBroken("MAX_STOPS_PER_DRIVER_SHIFT", f"stops_planned must be at most {MAX_STOPS_PER_DRIVER_SHIFT}")


def check_home_visit_move(current: str, wanted: str) -> None:
    """A home visit moves only along HOME_VISIT_MOVES."""
    if wanted not in HOME_VISIT_MOVES.get(current, ()):
        raise HomeserviceRuleBroken("HOME_VISIT_MOVES", f"cannot move from {current} to {wanted}")
