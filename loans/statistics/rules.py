"""Rules of statistics; the reason for each value is in docs/domains/statistics.md."""

from loans.statistics.errors import StatisticsRuleBroken
from loans.statistics.models import DailyFootfall

MAX_DAILY_VISITORS = 15000

MONTHLY_RETURN_MOVES = {
    'draft': ('checked',),
    'checked': ('draft', 'submitted'),
    'submitted': (),
}


def check_max_daily_visitors(daily_footfall: DailyFootfall) -> None:
    """visitors must be at most MAX_DAILY_VISITORS."""
    if daily_footfall.visitors > MAX_DAILY_VISITORS:
        raise StatisticsRuleBroken("MAX_DAILY_VISITORS", f"visitors must be at most {MAX_DAILY_VISITORS}")


def check_monthly_return_move(current: str, wanted: str) -> None:
    """A monthly return moves only along MONTHLY_RETURN_MOVES."""
    if wanted not in MONTHLY_RETURN_MOVES.get(current, ()):
        raise StatisticsRuleBroken("MONTHLY_RETURN_MOVES", f"cannot move from {current} to {wanted}")
