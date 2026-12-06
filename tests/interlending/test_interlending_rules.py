from datetime import date, timedelta

import pytest

from loans.interlending.errors import InterlendingRuleBroken
from loans.interlending.models import LendingRequest
from loans.interlending.rules import (
    PARTNER_REPLY_DAYS,
    check_lending_request_move,
    is_past_partner_reply_days,
)

START = date.fromisoformat('2026-01-05')


def build_lending_request(**changes):
    values = {'id': 'LEN-9', 'partner_library_id': 'REF-1', 'edition_id': 'REF-1', 'member_id': 'AB1', 'requested_on': '2026-01-05', 'status': 'requested'}
    values.update(changes)
    return LendingRequest(**values)


def test_partner_reply_days_waits_the_whole_period():
    assert not is_past_partner_reply_days(build_lending_request(requested_on=START.isoformat()), START + timedelta(days=PARTNER_REPLY_DAYS))


def test_partner_reply_days_lapses_the_day_after():
    assert is_past_partner_reply_days(build_lending_request(requested_on=START.isoformat()), START + timedelta(days=PARTNER_REPLY_DAYS + 1))


@pytest.mark.parametrize("current, wanted", [
    ('requested', 'accepted'),
    ('requested', 'declined'),
    ('requested', 'lapsed'),
    ('accepted', 'returned'),
])
def test_lending_request_allowed_moves(current, wanted):
    check_lending_request_move(current, wanted)


@pytest.mark.parametrize("current, wanted", [
    ('requested', 'requested'),
    ('requested', 'returned'),
    ('accepted', 'requested'),
    ('accepted', 'accepted'),
    ('accepted', 'declined'),
    ('accepted', 'lapsed'),
    ('declined', 'requested'),
    ('declined', 'accepted'),
    ('declined', 'declined'),
    ('declined', 'lapsed'),
    ('declined', 'returned'),
    ('lapsed', 'requested'),
    ('lapsed', 'accepted'),
    ('lapsed', 'declined'),
    ('lapsed', 'lapsed'),
    ('lapsed', 'returned'),
    ('returned', 'requested'),
    ('returned', 'accepted'),
    ('returned', 'declined'),
    ('returned', 'lapsed'),
    ('returned', 'returned'),
])
def test_lending_request_refused_moves(current, wanted):
    with pytest.raises(InterlendingRuleBroken):
        check_lending_request_move(current, wanted)
