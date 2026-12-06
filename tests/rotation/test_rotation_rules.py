from datetime import date, timedelta

import pytest

from loans.rotation.errors import RotationRuleBroken
from loans.rotation.models import RotationBatch
from loans.rotation.rules import (
    MAX_LINES_PER_ROTATION_BATCH,
    ROTATION_BATCH_LAPSE_DAYS,
    check_max_lines_per_rotation_batch,
    check_rotation_batch_move,
    check_weeding_list_move,
    is_past_rotation_batch_lapse_days,
)

START = date.fromisoformat('2026-01-05')


def build_rotation_batch(**changes):
    values = {'id': 'ROT-9', 'rotation_plan_id': 'REF-1', 'from_branch_id': 'REF-1', 'to_branch_id': 'REF-1', 'planned_on': '2026-01-05', 'status': 'planned'}
    values.update(changes)
    return RotationBatch(**values)


def test_max_lines_per_rotation_batch_allows_up_to_the_limit():
    check_max_lines_per_rotation_batch(MAX_LINES_PER_ROTATION_BATCH - 1)


def test_max_lines_per_rotation_batch_stops_at_the_limit():
    with pytest.raises(RotationRuleBroken):
        check_max_lines_per_rotation_batch(MAX_LINES_PER_ROTATION_BATCH)


def test_rotation_batch_lapse_days_waits_the_whole_period():
    assert not is_past_rotation_batch_lapse_days(build_rotation_batch(planned_on=START.isoformat()), START + timedelta(days=ROTATION_BATCH_LAPSE_DAYS))


def test_rotation_batch_lapse_days_lapses_the_day_after():
    assert is_past_rotation_batch_lapse_days(build_rotation_batch(planned_on=START.isoformat()), START + timedelta(days=ROTATION_BATCH_LAPSE_DAYS + 1))


@pytest.mark.parametrize("current, wanted", [
    ('planned', 'sent'),
    ('planned', 'lapsed'),
    ('sent', 'arrived'),
])
def test_rotation_batch_allowed_moves(current, wanted):
    check_rotation_batch_move(current, wanted)


@pytest.mark.parametrize("current, wanted", [
    ('planned', 'planned'),
    ('planned', 'arrived'),
    ('sent', 'planned'),
    ('sent', 'sent'),
    ('sent', 'lapsed'),
    ('arrived', 'planned'),
    ('arrived', 'sent'),
    ('arrived', 'arrived'),
    ('arrived', 'lapsed'),
    ('lapsed', 'planned'),
    ('lapsed', 'sent'),
    ('lapsed', 'arrived'),
    ('lapsed', 'lapsed'),
])
def test_rotation_batch_refused_moves(current, wanted):
    with pytest.raises(RotationRuleBroken):
        check_rotation_batch_move(current, wanted)


@pytest.mark.parametrize("current, wanted", [
    ('draft', 'approved'),
    ('approved', 'done'),
])
def test_weeding_list_allowed_moves(current, wanted):
    check_weeding_list_move(current, wanted)


@pytest.mark.parametrize("current, wanted", [
    ('draft', 'draft'),
    ('draft', 'done'),
    ('approved', 'draft'),
    ('approved', 'approved'),
    ('done', 'draft'),
    ('done', 'approved'),
    ('done', 'done'),
])
def test_weeding_list_refused_moves(current, wanted):
    with pytest.raises(RotationRuleBroken):
        check_weeding_list_move(current, wanted)
