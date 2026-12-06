"""Rules of schools library service; the reason for each value is in docs/domains/schools.md."""
from datetime import date

from loans.schools.errors import SchoolsRuleBroken
from loans.schools.models import ExchangeRound

MAX_ITEMS_PER_TOPIC_BOX = 35
MAX_EXCHANGE_ROUND_DAYS = 100

TOPIC_BOX_MOVES = {
    'packing': ('with_school',),
    'with_school': ('back',),
    'back': (),
}


def check_max_items_per_topic_box(already: int) -> None:
    """At most MAX_ITEMS_PER_TOPIC_BOX topic box item records may share one topic_box_id."""
    if already >= MAX_ITEMS_PER_TOPIC_BOX:
        raise SchoolsRuleBroken("MAX_ITEMS_PER_TOPIC_BOX", f"at most {MAX_ITEMS_PER_TOPIC_BOX} per topic_box_id")


def check_max_exchange_round_days(exchange_round: ExchangeRound) -> None:
    """ends_on must fall on or after starts_on and at most MAX_EXCHANGE_ROUND_DAYS days later."""
    span = (date.fromisoformat(exchange_round.ends_on) - date.fromisoformat(exchange_round.starts_on)).days
    if span < 0:
        raise SchoolsRuleBroken("MAX_EXCHANGE_ROUND_DAYS", "ends_on is before starts_on")
    if span > MAX_EXCHANGE_ROUND_DAYS:
        raise SchoolsRuleBroken("MAX_EXCHANGE_ROUND_DAYS", f"at most {MAX_EXCHANGE_ROUND_DAYS} days from starts_on to ends_on")


def check_topic_box_move(current: str, wanted: str) -> None:
    """A topic box moves only along TOPIC_BOX_MOVES."""
    if wanted not in TOPIC_BOX_MOVES.get(current, ()):
        raise SchoolsRuleBroken("TOPIC_BOX_MOVES", f"cannot move from {current} to {wanted}")
