"""Rules of local studies; the reason for each value is in docs/domains/localstudies.md."""

from loans.localstudies.errors import LocalstudiesRuleBroken

MAX_ITEMS_PER_ARCHIVE_BOX = 80
MAX_READING_ROOM_REQUESTS_PER_ITEM = 3

READING_ROOM_REQUEST_MOVES = {
    'requested': ('fetched', 'refused'),
    'fetched': ('returned_to_store',),
    'returned_to_store': (),
    'refused': (),
}

DIGITISATION_JOB_MOVES = {
    'queued': ('scanning',),
    'scanning': ('done',),
    'done': (),
}


def check_max_items_per_archive_box(already: int) -> None:
    """At most MAX_ITEMS_PER_ARCHIVE_BOX archive item records may share one archive_box_id."""
    if already >= MAX_ITEMS_PER_ARCHIVE_BOX:
        raise LocalstudiesRuleBroken("MAX_ITEMS_PER_ARCHIVE_BOX", f"at most {MAX_ITEMS_PER_ARCHIVE_BOX} per archive_box_id")


def check_max_reading_room_requests_per_item(already: int) -> None:
    """At most MAX_READING_ROOM_REQUESTS_PER_ITEM reading room request records may share one archive_item_id."""
    if already >= MAX_READING_ROOM_REQUESTS_PER_ITEM:
        raise LocalstudiesRuleBroken("MAX_READING_ROOM_REQUESTS_PER_ITEM", f"at most {MAX_READING_ROOM_REQUESTS_PER_ITEM} per archive_item_id")


def check_reading_room_request_move(current: str, wanted: str) -> None:
    """A reading room request moves only along READING_ROOM_REQUEST_MOVES."""
    if wanted not in READING_ROOM_REQUEST_MOVES.get(current, ()):
        raise LocalstudiesRuleBroken("READING_ROOM_REQUEST_MOVES", f"cannot move from {current} to {wanted}")


def check_digitisation_job_move(current: str, wanted: str) -> None:
    """A digitisation job moves only along DIGITISATION_JOB_MOVES."""
    if wanted not in DIGITISATION_JOB_MOVES.get(current, ()):
        raise LocalstudiesRuleBroken("DIGITISATION_JOB_MOVES", f"cannot move from {current} to {wanted}")
