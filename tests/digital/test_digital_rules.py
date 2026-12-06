from datetime import date, timedelta

import pytest

from loans.digital.errors import DigitalRuleBroken
from loans.digital.models import DigitalLending
from loans.digital.rules import (
    MAX_DEVICES_PER_MEMBER,
    MAX_DIGITAL_LENDING_DAYS,
    MAX_WAITLIST_PER_LICENCE,
    check_max_devices_per_member,
    check_max_digital_lending_days,
    check_max_waitlist_per_licence,
)

START = date.fromisoformat('2026-01-05')


def build_digital_lending(**changes):
    values = {'id': 'DIG-9', 'digital_licence_id': 'REF-1', 'member_id': 'AB1', 'started_on': '2026-01-05', 'ends_on': '2026-01-05'}
    values.update(changes)
    return DigitalLending(**values)


def test_max_digital_lending_days_allows_the_whole_window():
    check_max_digital_lending_days(build_digital_lending(started_on=START.isoformat(), ends_on=(START + timedelta(days=MAX_DIGITAL_LENDING_DAYS)).isoformat()))


def test_max_digital_lending_days_refuses_a_day_more():
    with pytest.raises(DigitalRuleBroken):
        check_max_digital_lending_days(build_digital_lending(started_on=START.isoformat(), ends_on=(START + timedelta(days=MAX_DIGITAL_LENDING_DAYS + 1)).isoformat()))


def test_max_digital_lending_days_refuses_an_end_before_the_start():
    with pytest.raises(DigitalRuleBroken):
        check_max_digital_lending_days(build_digital_lending(started_on=START.isoformat(), ends_on=(START - timedelta(days=1)).isoformat()))


def test_max_devices_per_member_allows_up_to_the_limit():
    check_max_devices_per_member(MAX_DEVICES_PER_MEMBER - 1)


def test_max_devices_per_member_stops_at_the_limit():
    with pytest.raises(DigitalRuleBroken):
        check_max_devices_per_member(MAX_DEVICES_PER_MEMBER)


def test_max_waitlist_per_licence_allows_up_to_the_limit():
    check_max_waitlist_per_licence(MAX_WAITLIST_PER_LICENCE - 1)


def test_max_waitlist_per_licence_stops_at_the_limit():
    with pytest.raises(DigitalRuleBroken):
        check_max_waitlist_per_licence(MAX_WAITLIST_PER_LICENCE)
