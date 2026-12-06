"""Rules of public computers; the reason for each value is in docs/domains/publicpc.md."""

from loans.publicpc.errors import PublicpcRuleBroken
from loans.publicpc.models import ComputerBooking, PrintJob

MAX_BOOKING_MINUTES = 120
MAX_PAGES_PER_PRINT_JOB = 200


def check_max_booking_minutes(computer_booking: ComputerBooking) -> None:
    """minutes must be at most MAX_BOOKING_MINUTES."""
    if computer_booking.minutes > MAX_BOOKING_MINUTES:
        raise PublicpcRuleBroken("MAX_BOOKING_MINUTES", f"minutes must be at most {MAX_BOOKING_MINUTES}")


def check_max_pages_per_print_job(print_job: PrintJob) -> None:
    """pages must be at most MAX_PAGES_PER_PRINT_JOB."""
    if print_job.pages > MAX_PAGES_PER_PRINT_JOB:
        raise PublicpcRuleBroken("MAX_PAGES_PER_PRINT_JOB", f"pages must be at most {MAX_PAGES_PER_PRINT_JOB}")
