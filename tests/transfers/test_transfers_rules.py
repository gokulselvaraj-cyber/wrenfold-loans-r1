from datetime import date, timedelta

import pytest

from loans.transfers.errors import TransfersRuleBroken
from loans.transfers.models import TransferRequest
from loans.transfers.rules import (
    MAX_LINES_PER_CRATE,
    TRANSFER_LAPSE_DAYS,
    check_max_lines_per_crate,
    check_transfer_request_move,
    is_past_transfer_lapse_days,
)

START = date.fromisoformat('2026-01-05')


def build_transfer_request(**changes):
    values = {'id': 'TRA-9', 'copy_id': 'REF-1', 'from_branch_id': 'REF-1', 'to_branch_id': 'REF-1', 'requested_on': '2026-01-05', 'status': 'requested'}
    values.update(changes)
    return TransferRequest(**values)


def test_max_lines_per_crate_allows_up_to_the_limit():
    check_max_lines_per_crate(MAX_LINES_PER_CRATE - 1)


def test_max_lines_per_crate_stops_at_the_limit():
    with pytest.raises(TransfersRuleBroken):
        check_max_lines_per_crate(MAX_LINES_PER_CRATE)


def test_transfer_lapse_days_waits_the_whole_period():
    assert not is_past_transfer_lapse_days(build_transfer_request(requested_on=START.isoformat()), START + timedelta(days=TRANSFER_LAPSE_DAYS))


def test_transfer_lapse_days_lapses_the_day_after():
    assert is_past_transfer_lapse_days(build_transfer_request(requested_on=START.isoformat()), START + timedelta(days=TRANSFER_LAPSE_DAYS + 1))


@pytest.mark.parametrize("current, wanted", [
    ('requested', 'packed'),
    ('requested', 'lapsed'),
    ('packed', 'delivered'),
])
def test_transfer_request_allowed_moves(current, wanted):
    check_transfer_request_move(current, wanted)


@pytest.mark.parametrize("current, wanted", [
    ('requested', 'requested'),
    ('requested', 'delivered'),
    ('packed', 'requested'),
    ('packed', 'packed'),
    ('packed', 'lapsed'),
    ('delivered', 'requested'),
    ('delivered', 'packed'),
    ('delivered', 'delivered'),
    ('delivered', 'lapsed'),
    ('lapsed', 'requested'),
    ('lapsed', 'packed'),
    ('lapsed', 'delivered'),
    ('lapsed', 'lapsed'),
])
def test_transfer_request_refused_moves(current, wanted):
    with pytest.raises(TransfersRuleBroken):
        check_transfer_request_move(current, wanted)
