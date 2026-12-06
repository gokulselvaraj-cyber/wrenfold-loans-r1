import pytest

from loans.localstudies.errors import LocalstudiesRuleBroken
from loans.localstudies.rules import (
    MAX_ITEMS_PER_ARCHIVE_BOX,
    MAX_READING_ROOM_REQUESTS_PER_ITEM,
    check_digitisation_job_move,
    check_max_items_per_archive_box,
    check_max_reading_room_requests_per_item,
    check_reading_room_request_move,
)


def test_max_items_per_archive_box_allows_up_to_the_limit():
    check_max_items_per_archive_box(MAX_ITEMS_PER_ARCHIVE_BOX - 1)


def test_max_items_per_archive_box_stops_at_the_limit():
    with pytest.raises(LocalstudiesRuleBroken):
        check_max_items_per_archive_box(MAX_ITEMS_PER_ARCHIVE_BOX)


def test_max_reading_room_requests_per_item_allows_up_to_the_limit():
    check_max_reading_room_requests_per_item(MAX_READING_ROOM_REQUESTS_PER_ITEM - 1)


def test_max_reading_room_requests_per_item_stops_at_the_limit():
    with pytest.raises(LocalstudiesRuleBroken):
        check_max_reading_room_requests_per_item(MAX_READING_ROOM_REQUESTS_PER_ITEM)


@pytest.mark.parametrize("current, wanted", [
    ('requested', 'fetched'),
    ('requested', 'refused'),
    ('fetched', 'returned_to_store'),
])
def test_reading_room_request_allowed_moves(current, wanted):
    check_reading_room_request_move(current, wanted)


@pytest.mark.parametrize("current, wanted", [
    ('requested', 'requested'),
    ('requested', 'returned_to_store'),
    ('fetched', 'requested'),
    ('fetched', 'fetched'),
    ('fetched', 'refused'),
    ('returned_to_store', 'requested'),
    ('returned_to_store', 'fetched'),
    ('returned_to_store', 'returned_to_store'),
    ('returned_to_store', 'refused'),
    ('refused', 'requested'),
    ('refused', 'fetched'),
    ('refused', 'returned_to_store'),
    ('refused', 'refused'),
])
def test_reading_room_request_refused_moves(current, wanted):
    with pytest.raises(LocalstudiesRuleBroken):
        check_reading_room_request_move(current, wanted)


@pytest.mark.parametrize("current, wanted", [
    ('queued', 'scanning'),
    ('scanning', 'done'),
])
def test_digitisation_job_allowed_moves(current, wanted):
    check_digitisation_job_move(current, wanted)


@pytest.mark.parametrize("current, wanted", [
    ('queued', 'queued'),
    ('queued', 'done'),
    ('scanning', 'queued'),
    ('scanning', 'scanning'),
    ('done', 'queued'),
    ('done', 'scanning'),
    ('done', 'done'),
])
def test_digitisation_job_refused_moves(current, wanted):
    with pytest.raises(LocalstudiesRuleBroken):
        check_digitisation_job_move(current, wanted)
