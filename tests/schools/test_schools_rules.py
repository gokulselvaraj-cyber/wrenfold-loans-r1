from datetime import date, timedelta

import pytest

from loans.schools.errors import SchoolsRuleBroken
from loans.schools.models import ExchangeRound
from loans.schools.rules import (
    MAX_EXCHANGE_ROUND_DAYS,
    MAX_ITEMS_PER_TOPIC_BOX,
    check_max_exchange_round_days,
    check_max_items_per_topic_box,
    check_topic_box_move,
)

START = date.fromisoformat('2026-01-05')


def build_exchange_round(**changes):
    values = {'id': 'EXC-9', 'term_code': 'AB1', 'starts_on': '2026-01-05', 'ends_on': '2026-01-05'}
    values.update(changes)
    return ExchangeRound(**values)


def test_max_items_per_topic_box_allows_up_to_the_limit():
    check_max_items_per_topic_box(MAX_ITEMS_PER_TOPIC_BOX - 1)


def test_max_items_per_topic_box_stops_at_the_limit():
    with pytest.raises(SchoolsRuleBroken):
        check_max_items_per_topic_box(MAX_ITEMS_PER_TOPIC_BOX)


def test_max_exchange_round_days_allows_the_whole_window():
    check_max_exchange_round_days(build_exchange_round(starts_on=START.isoformat(), ends_on=(START + timedelta(days=MAX_EXCHANGE_ROUND_DAYS)).isoformat()))


def test_max_exchange_round_days_refuses_a_day_more():
    with pytest.raises(SchoolsRuleBroken):
        check_max_exchange_round_days(build_exchange_round(starts_on=START.isoformat(), ends_on=(START + timedelta(days=MAX_EXCHANGE_ROUND_DAYS + 1)).isoformat()))


def test_max_exchange_round_days_refuses_an_end_before_the_start():
    with pytest.raises(SchoolsRuleBroken):
        check_max_exchange_round_days(build_exchange_round(starts_on=START.isoformat(), ends_on=(START - timedelta(days=1)).isoformat()))


@pytest.mark.parametrize("current, wanted", [
    ('packing', 'with_school'),
    ('with_school', 'back'),
])
def test_topic_box_allowed_moves(current, wanted):
    check_topic_box_move(current, wanted)


@pytest.mark.parametrize("current, wanted", [
    ('packing', 'packing'),
    ('packing', 'back'),
    ('with_school', 'packing'),
    ('with_school', 'with_school'),
    ('back', 'packing'),
    ('back', 'with_school'),
    ('back', 'back'),
])
def test_topic_box_refused_moves(current, wanted):
    with pytest.raises(SchoolsRuleBroken):
        check_topic_box_move(current, wanted)
