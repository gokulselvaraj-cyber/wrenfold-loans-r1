import pytest

from loans.suggestions.errors import SuggestionsRuleBroken
from loans.suggestions.rules import (
    MAX_OPEN_SUGGESTIONS_PER_MEMBER,
    check_max_open_suggestions_per_member,
    check_purchase_suggestion_move,
)


def test_max_open_suggestions_per_member_allows_up_to_the_limit():
    check_max_open_suggestions_per_member(MAX_OPEN_SUGGESTIONS_PER_MEMBER - 1)


def test_max_open_suggestions_per_member_stops_at_the_limit():
    with pytest.raises(SuggestionsRuleBroken):
        check_max_open_suggestions_per_member(MAX_OPEN_SUGGESTIONS_PER_MEMBER)


@pytest.mark.parametrize("current, wanted", [
    ('new', 'reviewed'),
    ('reviewed', 'bought'),
    ('reviewed', 'declined'),
])
def test_purchase_suggestion_allowed_moves(current, wanted):
    check_purchase_suggestion_move(current, wanted)


@pytest.mark.parametrize("current, wanted", [
    ('new', 'new'),
    ('new', 'bought'),
    ('new', 'declined'),
    ('reviewed', 'new'),
    ('reviewed', 'reviewed'),
    ('bought', 'new'),
    ('bought', 'reviewed'),
    ('bought', 'bought'),
    ('bought', 'declined'),
    ('declined', 'new'),
    ('declined', 'reviewed'),
    ('declined', 'bought'),
    ('declined', 'declined'),
])
def test_purchase_suggestion_refused_moves(current, wanted):
    with pytest.raises(SuggestionsRuleBroken):
        check_purchase_suggestion_move(current, wanted)
