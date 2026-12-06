from datetime import date, timedelta

import pytest

from loans.facilities.errors import FacilitiesRuleBroken
from loans.facilities.models import ServiceContract
from loans.facilities.rules import (
    MAX_CONTRACT_DAYS,
    check_fault_report_move,
    check_max_contract_days,
)

START = date.fromisoformat('2026-01-05')


def build_service_contract(**changes):
    values = {'id': 'SER-9', 'contractor_code': 'AB1', 'kind_code': 'AB1', 'starts_on': '2026-01-05', 'ends_on': '2026-01-05', 'annual_pence': 100}
    values.update(changes)
    return ServiceContract(**values)


def test_max_contract_days_allows_the_whole_window():
    check_max_contract_days(build_service_contract(starts_on=START.isoformat(), ends_on=(START + timedelta(days=MAX_CONTRACT_DAYS)).isoformat()))


def test_max_contract_days_refuses_a_day_more():
    with pytest.raises(FacilitiesRuleBroken):
        check_max_contract_days(build_service_contract(starts_on=START.isoformat(), ends_on=(START + timedelta(days=MAX_CONTRACT_DAYS + 1)).isoformat()))


def test_max_contract_days_refuses_an_end_before_the_start():
    with pytest.raises(FacilitiesRuleBroken):
        check_max_contract_days(build_service_contract(starts_on=START.isoformat(), ends_on=(START - timedelta(days=1)).isoformat()))


@pytest.mark.parametrize("current, wanted", [
    ('reported', 'assigned'),
    ('reported', 'closed'),
    ('assigned', 'fixed'),
    ('fixed', 'closed'),
])
def test_fault_report_allowed_moves(current, wanted):
    check_fault_report_move(current, wanted)


@pytest.mark.parametrize("current, wanted", [
    ('reported', 'reported'),
    ('reported', 'fixed'),
    ('assigned', 'reported'),
    ('assigned', 'assigned'),
    ('assigned', 'closed'),
    ('fixed', 'reported'),
    ('fixed', 'assigned'),
    ('fixed', 'fixed'),
    ('closed', 'reported'),
    ('closed', 'assigned'),
    ('closed', 'fixed'),
    ('closed', 'closed'),
])
def test_fault_report_refused_moves(current, wanted):
    with pytest.raises(FacilitiesRuleBroken):
        check_fault_report_move(current, wanted)
