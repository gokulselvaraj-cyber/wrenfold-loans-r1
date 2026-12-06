from datetime import date, timedelta

import pytest

from loans.membership.errors import MembershipRuleBroken
from loans.membership.models import Membership
from loans.membership.rules import (
    MAX_ACTIVE_CARDS_PER_MEMBERSHIP,
    MAX_MEMBERSHIP_TERM_DAYS,
    MEMBERSHIP_LAPSE_GRACE_DAYS,
    check_library_card_move,
    check_max_active_cards_per_membership,
    check_max_membership_term_days,
    check_membership_move,
    is_past_membership_lapse_grace_days,
)

START = date.fromisoformat('2026-01-05')


def build_membership(**changes):
    values = {'id': 'MEM-9', 'member_id': 'AB1', 'category_id': 'REF-1', 'home_branch': 'AB1', 'started_on': '2026-01-05', 'expires_on': '2026-01-05', 'status': 'active'}
    values.update(changes)
    return Membership(**values)


def test_max_active_cards_per_membership_allows_up_to_the_limit():
    check_max_active_cards_per_membership(MAX_ACTIVE_CARDS_PER_MEMBERSHIP - 1)


def test_max_active_cards_per_membership_stops_at_the_limit():
    with pytest.raises(MembershipRuleBroken):
        check_max_active_cards_per_membership(MAX_ACTIVE_CARDS_PER_MEMBERSHIP)


def test_max_membership_term_days_allows_the_whole_window():
    check_max_membership_term_days(build_membership(started_on=START.isoformat(), expires_on=(START + timedelta(days=MAX_MEMBERSHIP_TERM_DAYS)).isoformat()))


def test_max_membership_term_days_refuses_a_day_more():
    with pytest.raises(MembershipRuleBroken):
        check_max_membership_term_days(build_membership(started_on=START.isoformat(), expires_on=(START + timedelta(days=MAX_MEMBERSHIP_TERM_DAYS + 1)).isoformat()))


def test_max_membership_term_days_refuses_an_end_before_the_start():
    with pytest.raises(MembershipRuleBroken):
        check_max_membership_term_days(build_membership(started_on=START.isoformat(), expires_on=(START - timedelta(days=1)).isoformat()))


def test_membership_lapse_grace_days_waits_the_whole_period():
    assert not is_past_membership_lapse_grace_days(build_membership(expires_on=START.isoformat()), START + timedelta(days=MEMBERSHIP_LAPSE_GRACE_DAYS))


def test_membership_lapse_grace_days_lapses_the_day_after():
    assert is_past_membership_lapse_grace_days(build_membership(expires_on=START.isoformat()), START + timedelta(days=MEMBERSHIP_LAPSE_GRACE_DAYS + 1))


@pytest.mark.parametrize("current, wanted", [
    ('active', 'suspended'),
    ('active', 'lapsed'),
    ('active', 'closed'),
    ('suspended', 'active'),
    ('suspended', 'closed'),
    ('lapsed', 'active'),
    ('lapsed', 'closed'),
])
def test_membership_allowed_moves(current, wanted):
    check_membership_move(current, wanted)


@pytest.mark.parametrize("current, wanted", [
    ('active', 'active'),
    ('suspended', 'suspended'),
    ('suspended', 'lapsed'),
    ('lapsed', 'suspended'),
    ('lapsed', 'lapsed'),
    ('closed', 'active'),
    ('closed', 'suspended'),
    ('closed', 'lapsed'),
    ('closed', 'closed'),
])
def test_membership_refused_moves(current, wanted):
    with pytest.raises(MembershipRuleBroken):
        check_membership_move(current, wanted)


@pytest.mark.parametrize("current, wanted", [
    ('issued', 'reported_lost'),
    ('issued', 'cancelled'),
    ('reported_lost', 'cancelled'),
])
def test_library_card_allowed_moves(current, wanted):
    check_library_card_move(current, wanted)


@pytest.mark.parametrize("current, wanted", [
    ('issued', 'issued'),
    ('reported_lost', 'issued'),
    ('reported_lost', 'reported_lost'),
    ('cancelled', 'issued'),
    ('cancelled', 'reported_lost'),
    ('cancelled', 'cancelled'),
])
def test_library_card_refused_moves(current, wanted):
    with pytest.raises(MembershipRuleBroken):
        check_library_card_move(current, wanted)
