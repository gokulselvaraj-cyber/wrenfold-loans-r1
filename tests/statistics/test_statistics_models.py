import pytest

from loans.statistics.errors import StatisticsInputError
from loans.statistics.models import DailyFootfall, IssueTally, EnquiryTally, WifiSessionTally, MonthlyReturn


def make_daily_footfall(**changes):
    values = {'id': 'DAI-1', 'branch_id': 'REF-1', 'counted_on': '2026-01-05', 'visitors': 1}
    values.update(changes)
    return DailyFootfall(**values)


def test_daily_footfall_takes_good_values():
    make_daily_footfall().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('branch_id', ''),
    ('branch_id', 'has space'),
    ('counted_on', '2026-13-01'),
    ('counted_on', ''),
    ('visitors', -1),
    ('visitors', 20001),
])
def test_daily_footfall_refuses_bad_values(field, value):
    with pytest.raises(StatisticsInputError):
        make_daily_footfall(**{field: value}).check()


def test_daily_footfall_row_round_trip():
    daily_footfall = make_daily_footfall()
    assert DailyFootfall.from_row(daily_footfall.as_row()) == daily_footfall


def make_issue_tally(**changes):
    values = {'id': 'ISS-1', 'branch_id': 'REF-1', 'counted_on': '2026-01-05', 'issues': 1, 'returns': 1}
    values.update(changes)
    return IssueTally(**values)


def test_issue_tally_takes_good_values():
    make_issue_tally().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('branch_id', ''),
    ('branch_id', 'has space'),
    ('counted_on', '2026-13-01'),
    ('counted_on', ''),
    ('issues', -1),
    ('issues', 20001),
    ('returns', -1),
    ('returns', 20001),
])
def test_issue_tally_refuses_bad_values(field, value):
    with pytest.raises(StatisticsInputError):
        make_issue_tally(**{field: value}).check()


def test_issue_tally_row_round_trip():
    issue_tally = make_issue_tally()
    assert IssueTally.from_row(issue_tally.as_row()) == issue_tally


def make_enquiry_tally(**changes):
    values = {'id': 'ENQ-1', 'branch_id': 'REF-1', 'counted_on': '2026-01-05', 'enquiries': 1, 'channel_code': 'AB1'}
    values.update(changes)
    return EnquiryTally(**values)


def test_enquiry_tally_takes_good_values():
    make_enquiry_tally().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('branch_id', ''),
    ('branch_id', 'has space'),
    ('counted_on', '2026-13-01'),
    ('counted_on', ''),
    ('enquiries', -1),
    ('enquiries', 5001),
    ('channel_code', ''),
    ('channel_code', 'AAAAAAAAA'),
    ('channel_code', 'ab'),
])
def test_enquiry_tally_refuses_bad_values(field, value):
    with pytest.raises(StatisticsInputError):
        make_enquiry_tally(**{field: value}).check()


def test_enquiry_tally_row_round_trip():
    enquiry_tally = make_enquiry_tally()
    assert EnquiryTally.from_row(enquiry_tally.as_row()) == enquiry_tally


def make_wifi_session_tally(**changes):
    values = {'id': 'WIF-1', 'branch_id': 'REF-1', 'counted_on': '2026-01-05', 'sessions': 1}
    values.update(changes)
    return WifiSessionTally(**values)


def test_wifi_session_tally_takes_good_values():
    make_wifi_session_tally().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('branch_id', ''),
    ('branch_id', 'has space'),
    ('counted_on', '2026-13-01'),
    ('counted_on', ''),
    ('sessions', -1),
    ('sessions', 20001),
])
def test_wifi_session_tally_refuses_bad_values(field, value):
    with pytest.raises(StatisticsInputError):
        make_wifi_session_tally(**{field: value}).check()


def test_wifi_session_tally_row_round_trip():
    wifi_session_tally = make_wifi_session_tally()
    assert WifiSessionTally.from_row(wifi_session_tally.as_row()) == wifi_session_tally


def make_monthly_return(**changes):
    values = {'id': 'MON-1', 'return_month': 'AB1', 'prepared_on': '2026-01-05', 'status': 'draft'}
    values.update(changes)
    return MonthlyReturn(**values)


def test_monthly_return_takes_good_values():
    make_monthly_return().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('return_month', ''),
    ('return_month', 'AAAAAAAA'),
    ('return_month', 'ab'),
    ('prepared_on', '2026-13-01'),
    ('prepared_on', ''),
    ('status', 'unknown'),
])
def test_monthly_return_refuses_bad_values(field, value):
    with pytest.raises(StatisticsInputError):
        make_monthly_return(**{field: value}).check()


def test_monthly_return_row_round_trip():
    monthly_return = make_monthly_return()
    assert MonthlyReturn.from_row(monthly_return.as_row()) == monthly_return
