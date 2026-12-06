"""Rules of branches; the reason for each value is in docs/domains/branches.md."""
from datetime import date

from loans.branches.errors import BranchesRuleBroken
from loans.branches.models import Closure, MobileStop

MAX_SESSIONS_PER_BRANCH = 14
MAX_PLANNED_CLOSURE_DAYS = 28
MAX_MOBILE_STOP_MINUTES = 180


def check_max_sessions_per_branch(already: int) -> None:
    """At most MAX_SESSIONS_PER_BRANCH opening session records may share one branch_id."""
    if already >= MAX_SESSIONS_PER_BRANCH:
        raise BranchesRuleBroken("MAX_SESSIONS_PER_BRANCH", f"at most {MAX_SESSIONS_PER_BRANCH} per branch_id")


def check_max_planned_closure_days(closure: Closure) -> None:
    """ends_on must fall on or after starts_on and at most MAX_PLANNED_CLOSURE_DAYS days later."""
    span = (date.fromisoformat(closure.ends_on) - date.fromisoformat(closure.starts_on)).days
    if span < 0:
        raise BranchesRuleBroken("MAX_PLANNED_CLOSURE_DAYS", "ends_on is before starts_on")
    if span > MAX_PLANNED_CLOSURE_DAYS:
        raise BranchesRuleBroken("MAX_PLANNED_CLOSURE_DAYS", f"at most {MAX_PLANNED_CLOSURE_DAYS} days from starts_on to ends_on")


def check_max_mobile_stop_minutes(mobile_stop: MobileStop) -> None:
    """minutes_parked must be at most MAX_MOBILE_STOP_MINUTES."""
    if mobile_stop.minutes_parked > MAX_MOBILE_STOP_MINUTES:
        raise BranchesRuleBroken("MAX_MOBILE_STOP_MINUTES", f"minutes_parked must be at most {MAX_MOBILE_STOP_MINUTES}")
