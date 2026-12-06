import pytest

from loans.catalogue.errors import CatalogueRuleBroken
from loans.catalogue.models import Edition
from loans.catalogue.rules import (
    MAX_COPIES_PER_EDITION,
    MAX_EDITION_PAGES,
    check_copy_move,
    check_max_copies_per_edition,
    check_max_edition_pages,
)


def build_edition(**changes):
    values = {'id': 'EDI-9', 'work_id': 'REF-1', 'publisher': 'Value', 'published_year': 1450, 'format_code': 'AB1', 'page_count': 1, 'series_id': None}
    values.update(changes)
    return Edition(**values)


def test_max_copies_per_edition_allows_up_to_the_limit():
    check_max_copies_per_edition(MAX_COPIES_PER_EDITION - 1)


def test_max_copies_per_edition_stops_at_the_limit():
    with pytest.raises(CatalogueRuleBroken):
        check_max_copies_per_edition(MAX_COPIES_PER_EDITION)


def test_max_edition_pages_allows_the_value_itself():
    check_max_edition_pages(build_edition(page_count=MAX_EDITION_PAGES))


def test_max_edition_pages_refuses_one_past_it():
    with pytest.raises(CatalogueRuleBroken):
        check_max_edition_pages(build_edition(page_count=MAX_EDITION_PAGES + 1))


@pytest.mark.parametrize("current, wanted", [
    ('on_shelf', 'on_loan'),
    ('on_shelf', 'in_transit'),
    ('on_shelf', 'missing'),
    ('on_shelf', 'withdrawn'),
    ('on_loan', 'on_shelf'),
    ('on_loan', 'missing'),
    ('in_transit', 'on_shelf'),
    ('in_transit', 'missing'),
    ('missing', 'on_shelf'),
    ('missing', 'withdrawn'),
])
def test_copy_allowed_moves(current, wanted):
    check_copy_move(current, wanted)


@pytest.mark.parametrize("current, wanted", [
    ('on_shelf', 'on_shelf'),
    ('on_loan', 'on_loan'),
    ('on_loan', 'in_transit'),
    ('on_loan', 'withdrawn'),
    ('in_transit', 'on_loan'),
    ('in_transit', 'in_transit'),
    ('in_transit', 'withdrawn'),
    ('missing', 'on_loan'),
    ('missing', 'in_transit'),
    ('missing', 'missing'),
    ('withdrawn', 'on_shelf'),
    ('withdrawn', 'on_loan'),
    ('withdrawn', 'in_transit'),
    ('withdrawn', 'missing'),
    ('withdrawn', 'withdrawn'),
])
def test_copy_refused_moves(current, wanted):
    with pytest.raises(CatalogueRuleBroken):
        check_copy_move(current, wanted)
