import pytest

from loans.catalogue.errors import CatalogueInputError
from loans.catalogue.models import Subject, Work, Series, Edition, Copy


def make_subject(**changes):
    values = {'id': 'SUB-1', 'code': 'AB1', 'label': 'Value', 'parent_id': None}
    values.update(changes)
    return Subject(**values)


def test_subject_takes_good_values():
    make_subject().check()


def test_subject_takes_a_filled_parent_id():
    make_subject(parent_id='REF-1').check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('code', ''),
    ('code', 'AAAAAAAAA'),
    ('code', 'ab'),
    ('label', ''),
    ('label', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('parent_id', ''),
    ('parent_id', 'has space'),
])
def test_subject_refuses_bad_values(field, value):
    with pytest.raises(CatalogueInputError):
        make_subject(**{field: value}).check()


def test_subject_row_round_trip():
    subject = make_subject()
    assert Subject.from_row(subject.as_row()) == subject


def make_work(**changes):
    values = {'id': 'WOR-1', 'title': 'Value', 'author_name': 'Value', 'subject_id': 'REF-1', 'first_published': 1450, 'language_code': 'AB1'}
    values.update(changes)
    return Work(**values)


def test_work_takes_good_values():
    make_work().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('title', ''),
    ('title', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('author_name', ''),
    ('author_name', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('subject_id', ''),
    ('subject_id', 'has space'),
    ('first_published', 1449),
    ('first_published', 2101),
    ('language_code', ''),
    ('language_code', 'AAAA'),
    ('language_code', 'ab'),
])
def test_work_refuses_bad_values(field, value):
    with pytest.raises(CatalogueInputError):
        make_work(**{field: value}).check()


def test_work_row_round_trip():
    work = make_work()
    assert Work.from_row(work.as_row()) == work


def make_series(**changes):
    values = {'id': 'SER-1', 'name': 'Value', 'publisher': 'Value', 'planned_volumes': 1}
    values.update(changes)
    return Series(**values)


def test_series_takes_good_values():
    make_series().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('name', ''),
    ('name', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('publisher', ''),
    ('publisher', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('planned_volumes', 0),
    ('planned_volumes', 201),
])
def test_series_refuses_bad_values(field, value):
    with pytest.raises(CatalogueInputError):
        make_series(**{field: value}).check()


def test_series_row_round_trip():
    series = make_series()
    assert Series.from_row(series.as_row()) == series


def make_edition(**changes):
    values = {'id': 'EDI-1', 'work_id': 'REF-1', 'publisher': 'Value', 'published_year': 1450, 'format_code': 'AB1', 'page_count': 1, 'series_id': None}
    values.update(changes)
    return Edition(**values)


def test_edition_takes_good_values():
    make_edition().check()


def test_edition_takes_a_filled_series_id():
    make_edition(series_id='REF-1').check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('work_id', ''),
    ('work_id', 'has space'),
    ('publisher', ''),
    ('publisher', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('published_year', 1449),
    ('published_year', 2101),
    ('format_code', ''),
    ('format_code', 'AAAAAAA'),
    ('format_code', 'ab'),
    ('page_count', 0),
    ('page_count', 5001),
    ('series_id', ''),
    ('series_id', 'has space'),
])
def test_edition_refuses_bad_values(field, value):
    with pytest.raises(CatalogueInputError):
        make_edition(**{field: value}).check()


def test_edition_row_round_trip():
    edition = make_edition()
    assert Edition.from_row(edition.as_row()) == edition


def make_copy(**changes):
    values = {'id': 'COP-1', 'edition_id': 'REF-1', 'branch_code': 'AB1', 'shelf_mark': 'Value', 'acquired_on': '2026-01-05', 'status': 'on_shelf'}
    values.update(changes)
    return Copy(**values)


def test_copy_takes_good_values():
    make_copy().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('edition_id', ''),
    ('edition_id', 'has space'),
    ('branch_code', ''),
    ('branch_code', 'AAAAAAAAA'),
    ('branch_code', 'ab'),
    ('shelf_mark', ''),
    ('shelf_mark', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('acquired_on', '2026-13-01'),
    ('acquired_on', ''),
    ('status', 'unknown'),
])
def test_copy_refuses_bad_values(field, value):
    with pytest.raises(CatalogueInputError):
        make_copy(**{field: value}).check()


def test_copy_row_round_trip():
    copy = make_copy()
    assert Copy.from_row(copy.as_row()) == copy
