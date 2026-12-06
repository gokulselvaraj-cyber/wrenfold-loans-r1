from datetime import date, timedelta

import pytest

from loans.branches.errors import BranchesRuleBroken
from loans.branches.models import Closure, MobileStop
from loans.branches.rules import (
    MAX_MOBILE_STOP_MINUTES,
    MAX_PLANNED_CLOSURE_DAYS,
    MAX_SESSIONS_PER_BRANCH,
    check_max_mobile_stop_minutes,
    check_max_planned_closure_days,
    check_max_sessions_per_branch,
)

START = date.fromisoformat('2026-01-05')


def build_closure(**changes):
    values = {'id': 'CLO-9', 'branch_id': 'REF-1', 'starts_on': '2026-01-05', 'ends_on': '2026-01-05', 'reason_code': 'AB1'}
    values.update(changes)
    return Closure(**values)


def build_mobile_stop(**changes):
    values = {'id': 'MOB-9', 'route_code': 'AB1', 'stop_label': 'Value', 'weekday': 1, 'arrives_at': '09:30', 'minutes_parked': 5}
    values.update(changes)
    return MobileStop(**values)


def test_max_sessions_per_branch_allows_up_to_the_limit():
    check_max_sessions_per_branch(MAX_SESSIONS_PER_BRANCH - 1)


def test_max_sessions_per_branch_stops_at_the_limit():
    with pytest.raises(BranchesRuleBroken):
        check_max_sessions_per_branch(MAX_SESSIONS_PER_BRANCH)


def test_max_planned_closure_days_allows_the_whole_window():
    check_max_planned_closure_days(build_closure(starts_on=START.isoformat(), ends_on=(START + timedelta(days=MAX_PLANNED_CLOSURE_DAYS)).isoformat()))


def test_max_planned_closure_days_refuses_a_day_more():
    with pytest.raises(BranchesRuleBroken):
        check_max_planned_closure_days(build_closure(starts_on=START.isoformat(), ends_on=(START + timedelta(days=MAX_PLANNED_CLOSURE_DAYS + 1)).isoformat()))


def test_max_planned_closure_days_refuses_an_end_before_the_start():
    with pytest.raises(BranchesRuleBroken):
        check_max_planned_closure_days(build_closure(starts_on=START.isoformat(), ends_on=(START - timedelta(days=1)).isoformat()))


def test_max_mobile_stop_minutes_allows_the_value_itself():
    check_max_mobile_stop_minutes(build_mobile_stop(minutes_parked=MAX_MOBILE_STOP_MINUTES))


def test_max_mobile_stop_minutes_refuses_one_past_it():
    with pytest.raises(BranchesRuleBroken):
        check_max_mobile_stop_minutes(build_mobile_stop(minutes_parked=MAX_MOBILE_STOP_MINUTES + 1))
