import pytest

from loans.statistics.errors import StatisticsRuleBroken
from loans.statistics.models import DailyFootfall
from loans.statistics.rules import (
    MAX_DAILY_VISITORS,
    check_max_daily_visitors,
    check_monthly_return_move,
)


def build_daily_footfall(**changes):
    values = {'id': 'DAI-9', 'branch_id': 'REF-1', 'counted_on': '2026-01-05', 'visitors': 1}
    values.update(changes)
    return DailyFootfall(**values)


def test_max_daily_visitors_allows_the_value_itself():
    check_max_daily_visitors(build_daily_footfall(visitors=MAX_DAILY_VISITORS))


def test_max_daily_visitors_refuses_one_past_it():
    with pytest.raises(StatisticsRuleBroken):
        check_max_daily_visitors(build_daily_footfall(visitors=MAX_DAILY_VISITORS + 1))


@pytest.mark.parametrize("current, wanted", [
    ('draft', 'checked'),
    ('checked', 'draft'),
    ('checked', 'submitted'),
])
def test_monthly_return_allowed_moves(current, wanted):
    check_monthly_return_move(current, wanted)


@pytest.mark.parametrize("current, wanted", [
    ('draft', 'draft'),
    ('draft', 'submitted'),
    ('checked', 'checked'),
    ('submitted', 'draft'),
    ('submitted', 'checked'),
    ('submitted', 'submitted'),
])
def test_monthly_return_refused_moves(current, wanted):
    with pytest.raises(StatisticsRuleBroken):
        check_monthly_return_move(current, wanted)
