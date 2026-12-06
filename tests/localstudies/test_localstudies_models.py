import pytest

from loans.localstudies.errors import LocalstudiesInputError
from loans.localstudies.models import ArchiveCollection, ArchiveBox, ArchiveItem, ReadingRoomRequest, DigitisationJob


def make_archive_collection(**changes):
    values = {'id': 'ARC-1', 'code': 'AB1', 'title': 'Value', 'date_range': 'Value', 'access_code': 'AB1'}
    values.update(changes)
    return ArchiveCollection(**values)


def test_archive_collection_takes_good_values():
    make_archive_collection().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('code', ''),
    ('code', 'AAAAAAAAAAAAA'),
    ('code', 'ab'),
    ('title', ''),
    ('title', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('date_range', ''),
    ('date_range', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('access_code', ''),
    ('access_code', 'AAAAAAAAA'),
    ('access_code', 'ab'),
])
def test_archive_collection_refuses_bad_values(field, value):
    with pytest.raises(LocalstudiesInputError):
        make_archive_collection(**{field: value}).check()


def test_archive_collection_row_round_trip():
    archive_collection = make_archive_collection()
    assert ArchiveCollection.from_row(archive_collection.as_row()) == archive_collection


def make_archive_box(**changes):
    values = {'id': 'ARC-1', 'archive_collection_id': 'REF-1', 'box_label': 'AB1', 'store_location': 'Value'}
    values.update(changes)
    return ArchiveBox(**values)


def test_archive_box_takes_good_values():
    make_archive_box().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('archive_collection_id', ''),
    ('archive_collection_id', 'has space'),
    ('box_label', ''),
    ('box_label', 'AAAAAAAAAAAAAAAAA'),
    ('box_label', 'ab'),
    ('store_location', ''),
    ('store_location', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
])
def test_archive_box_refuses_bad_values(field, value):
    with pytest.raises(LocalstudiesInputError):
        make_archive_box(**{field: value}).check()


def test_archive_box_row_round_trip():
    archive_box = make_archive_box()
    assert ArchiveBox.from_row(archive_box.as_row()) == archive_box


def make_archive_item(**changes):
    values = {'id': 'ARC-1', 'archive_box_id': 'REF-1', 'item_label': 'AB1', 'description': 'Value', 'fragile': True}
    values.update(changes)
    return ArchiveItem(**values)


def test_archive_item_takes_good_values():
    make_archive_item().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('archive_box_id', ''),
    ('archive_box_id', 'has space'),
    ('item_label', ''),
    ('item_label', 'AAAAAAAAAAAAAAAAAAAAA'),
    ('item_label', 'ab'),
    ('description', ''),
    ('description', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('fragile', 'yes'),
])
def test_archive_item_refuses_bad_values(field, value):
    with pytest.raises(LocalstudiesInputError):
        make_archive_item(**{field: value}).check()


def test_archive_item_row_round_trip():
    archive_item = make_archive_item()
    assert ArchiveItem.from_row(archive_item.as_row()) == archive_item


def make_reading_room_request(**changes):
    values = {'id': 'REA-1', 'archive_item_id': 'REF-1', 'member_id': 'AB1', 'requested_for': '2026-01-05', 'status': 'requested'}
    values.update(changes)
    return ReadingRoomRequest(**values)


def test_reading_room_request_takes_good_values():
    make_reading_room_request().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('archive_item_id', ''),
    ('archive_item_id', 'has space'),
    ('member_id', ''),
    ('member_id', 'AAAAAAAAAAAAA'),
    ('member_id', 'ab'),
    ('requested_for', '2026-13-01'),
    ('requested_for', ''),
    ('status', 'unknown'),
])
def test_reading_room_request_refuses_bad_values(field, value):
    with pytest.raises(LocalstudiesInputError):
        make_reading_room_request(**{field: value}).check()


def test_reading_room_request_row_round_trip():
    reading_room_request = make_reading_room_request()
    assert ReadingRoomRequest.from_row(reading_room_request.as_row()) == reading_room_request


def make_digitisation_job(**changes):
    values = {'id': 'DIG-1', 'archive_item_id': 'REF-1', 'requested_on': '2026-01-05', 'pages': 1, 'status': 'queued'}
    values.update(changes)
    return DigitisationJob(**values)


def test_digitisation_job_takes_good_values():
    make_digitisation_job().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('archive_item_id', ''),
    ('archive_item_id', 'has space'),
    ('requested_on', '2026-13-01'),
    ('requested_on', ''),
    ('pages', 0),
    ('pages', 2001),
    ('status', 'unknown'),
])
def test_digitisation_job_refuses_bad_values(field, value):
    with pytest.raises(LocalstudiesInputError):
        make_digitisation_job(**{field: value}).check()


def test_digitisation_job_row_round_trip():
    digitisation_job = make_digitisation_job()
    assert DigitisationJob.from_row(digitisation_job.as_row()) == digitisation_job
