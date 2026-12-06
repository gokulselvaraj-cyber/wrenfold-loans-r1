from datetime import date, timedelta

import pytest

from loans.outreach.errors import OutreachRuleBroken
from loans.outreach.models import Campaign, LeafletRun
from loans.outreach.rules import (
    MAX_CAMPAIGN_DAYS,
    MAX_LEAFLETS_PER_RUN,
    check_max_campaign_days,
    check_max_leaflets_per_run,
)

START = date.fromisoformat('2026-01-05')


def build_campaign(**changes):
    values = {'id': 'CAM-9', 'code': 'AB1', 'label': 'Value', 'starts_on': '2026-01-05', 'ends_on': '2026-01-05'}
    values.update(changes)
    return Campaign(**values)


def build_leaflet_run(**changes):
    values = {'id': 'LEA-9', 'campaign_id': 'REF-1', 'printed_on': '2026-01-05', 'copies': 1}
    values.update(changes)
    return LeafletRun(**values)


def test_max_campaign_days_allows_the_whole_window():
    check_max_campaign_days(build_campaign(starts_on=START.isoformat(), ends_on=(START + timedelta(days=MAX_CAMPAIGN_DAYS)).isoformat()))


def test_max_campaign_days_refuses_a_day_more():
    with pytest.raises(OutreachRuleBroken):
        check_max_campaign_days(build_campaign(starts_on=START.isoformat(), ends_on=(START + timedelta(days=MAX_CAMPAIGN_DAYS + 1)).isoformat()))


def test_max_campaign_days_refuses_an_end_before_the_start():
    with pytest.raises(OutreachRuleBroken):
        check_max_campaign_days(build_campaign(starts_on=START.isoformat(), ends_on=(START - timedelta(days=1)).isoformat()))


def test_max_leaflets_per_run_allows_the_value_itself():
    check_max_leaflets_per_run(build_leaflet_run(copies=MAX_LEAFLETS_PER_RUN))


def test_max_leaflets_per_run_refuses_one_past_it():
    with pytest.raises(OutreachRuleBroken):
        check_max_leaflets_per_run(build_leaflet_run(copies=MAX_LEAFLETS_PER_RUN + 1))
