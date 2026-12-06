"""Rules of stock rotation; the reason for each value is in docs/domains/rotation.md."""
from datetime import date

from loans.rotation.errors import RotationRuleBroken
from loans.rotation.models import RotationBatch

MAX_LINES_PER_ROTATION_BATCH = 300
ROTATION_BATCH_LAPSE_DAYS = 30

ROTATION_BATCH_MOVES = {
    'planned': ('sent', 'lapsed'),
    'sent': ('arrived',),
    'arrived': (),
    'lapsed': (),
}

WEEDING_LIST_MOVES = {
    'draft': ('approved',),
    'approved': ('done',),
    'done': (),
}


def check_max_lines_per_rotation_batch(already: int) -> None:
    """At most MAX_LINES_PER_ROTATION_BATCH rotation line records may share one rotation_batch_id."""
    if already >= MAX_LINES_PER_ROTATION_BATCH:
        raise RotationRuleBroken("MAX_LINES_PER_ROTATION_BATCH", f"at most {MAX_LINES_PER_ROTATION_BATCH} per rotation_batch_id")


def is_past_rotation_batch_lapse_days(rotation_batch: RotationBatch, today: date) -> bool:
    """True once planned_on is more than ROTATION_BATCH_LAPSE_DAYS days before today."""
    return (today - date.fromisoformat(rotation_batch.planned_on)).days > ROTATION_BATCH_LAPSE_DAYS


def check_rotation_batch_move(current: str, wanted: str) -> None:
    """A rotation batch moves only along ROTATION_BATCH_MOVES."""
    if wanted not in ROTATION_BATCH_MOVES.get(current, ()):
        raise RotationRuleBroken("ROTATION_BATCH_MOVES", f"cannot move from {current} to {wanted}")


def check_weeding_list_move(current: str, wanted: str) -> None:
    """A weeding list moves only along WEEDING_LIST_MOVES."""
    if wanted not in WEEDING_LIST_MOVES.get(current, ()):
        raise RotationRuleBroken("WEEDING_LIST_MOVES", f"cannot move from {current} to {wanted}")
