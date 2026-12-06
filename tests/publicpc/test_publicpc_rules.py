import pytest

from loans.publicpc.errors import PublicpcRuleBroken
from loans.publicpc.models import ComputerBooking, PrintJob
from loans.publicpc.rules import (
    MAX_BOOKING_MINUTES,
    MAX_PAGES_PER_PRINT_JOB,
    check_max_booking_minutes,
    check_max_pages_per_print_job,
)


def build_computer_booking(**changes):
    values = {'id': 'COM-9', 'public_computer_id': 'REF-1', 'member_id': 'AB1', 'booked_for': '2026-01-05', 'starts_at': '09:30', 'minutes': 15}
    values.update(changes)
    return ComputerBooking(**values)


def build_print_job(**changes):
    values = {'id': 'PRI-9', 'public_computer_id': 'REF-1', 'print_price_band_id': 'REF-1', 'pages': 1, 'printed_on': '2026-01-05'}
    values.update(changes)
    return PrintJob(**values)


def test_max_booking_minutes_allows_the_value_itself():
    check_max_booking_minutes(build_computer_booking(minutes=MAX_BOOKING_MINUTES))


def test_max_booking_minutes_refuses_one_past_it():
    with pytest.raises(PublicpcRuleBroken):
        check_max_booking_minutes(build_computer_booking(minutes=MAX_BOOKING_MINUTES + 1))


def test_max_pages_per_print_job_allows_the_value_itself():
    check_max_pages_per_print_job(build_print_job(pages=MAX_PAGES_PER_PRINT_JOB))


def test_max_pages_per_print_job_refuses_one_past_it():
    with pytest.raises(PublicpcRuleBroken):
        check_max_pages_per_print_job(build_print_job(pages=MAX_PAGES_PER_PRINT_JOB + 1))
