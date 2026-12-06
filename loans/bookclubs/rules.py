"""Rules of book clubs; the reason for each value is in docs/domains/bookclubs.md."""
from datetime import date

from loans.bookclubs.errors import BookclubsRuleBroken
from loans.bookclubs.models import BookSet, SetBooking

MAX_SET_BOOKING_DAYS = 56
MAX_COPIES_PER_BOOK_SET = 15

SET_BOOKING_MOVES = {
    'requested': ('out', 'cancelled'),
    'out': ('back',),
    'back': (),
    'cancelled': (),
}


def check_max_set_booking_days(set_booking: SetBooking) -> None:
    """ends_on must fall on or after starts_on and at most MAX_SET_BOOKING_DAYS days later."""
    span = (date.fromisoformat(set_booking.ends_on) - date.fromisoformat(set_booking.starts_on)).days
    if span < 0:
        raise BookclubsRuleBroken("MAX_SET_BOOKING_DAYS", "ends_on is before starts_on")
    if span > MAX_SET_BOOKING_DAYS:
        raise BookclubsRuleBroken("MAX_SET_BOOKING_DAYS", f"at most {MAX_SET_BOOKING_DAYS} days from starts_on to ends_on")


def check_max_copies_per_book_set(book_set: BookSet) -> None:
    """copies must be at most MAX_COPIES_PER_BOOK_SET."""
    if book_set.copies > MAX_COPIES_PER_BOOK_SET:
        raise BookclubsRuleBroken("MAX_COPIES_PER_BOOK_SET", f"copies must be at most {MAX_COPIES_PER_BOOK_SET}")


def check_set_booking_move(current: str, wanted: str) -> None:
    """A set booking moves only along SET_BOOKING_MOVES."""
    if wanted not in SET_BOOKING_MOVES.get(current, ()):
        raise BookclubsRuleBroken("SET_BOOKING_MOVES", f"cannot move from {current} to {wanted}")
