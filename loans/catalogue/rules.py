"""Rules of catalogue; the reason for each value is in docs/domains/catalogue.md."""

from loans.catalogue.errors import CatalogueRuleBroken
from loans.catalogue.models import Edition

MAX_COPIES_PER_EDITION = 40
MAX_EDITION_PAGES = 4000

COPY_MOVES = {
    'on_shelf': ('on_loan', 'in_transit', 'missing', 'withdrawn'),
    'on_loan': ('on_shelf', 'missing'),
    'in_transit': ('on_shelf', 'missing'),
    'missing': ('on_shelf', 'withdrawn'),
    'withdrawn': (),
}


def check_max_copies_per_edition(already: int) -> None:
    """At most MAX_COPIES_PER_EDITION copy records may share one edition_id."""
    if already >= MAX_COPIES_PER_EDITION:
        raise CatalogueRuleBroken("MAX_COPIES_PER_EDITION", f"at most {MAX_COPIES_PER_EDITION} per edition_id")


def check_max_edition_pages(edition: Edition) -> None:
    """page_count must be at most MAX_EDITION_PAGES."""
    if edition.page_count > MAX_EDITION_PAGES:
        raise CatalogueRuleBroken("MAX_EDITION_PAGES", f"page_count must be at most {MAX_EDITION_PAGES}")


def check_copy_move(current: str, wanted: str) -> None:
    """A copy moves only along COPY_MOVES."""
    if wanted not in COPY_MOVES.get(current, ()):
        raise CatalogueRuleBroken("COPY_MOVES", f"cannot move from {current} to {wanted}")
