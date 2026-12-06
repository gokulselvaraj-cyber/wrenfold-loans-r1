import pytest

from loans.suggestions.errors import SuggestionsInputError
from loans.suggestions.models import PurchaseSuggestion, SuggestionVote, SuggestionReview, SuggestionReply


def make_purchase_suggestion(**changes):
    values = {'id': 'PUR-1', 'member_id': 'AB1', 'title_text': 'Value', 'suggested_on': '2026-01-05', 'status': 'new'}
    values.update(changes)
    return PurchaseSuggestion(**values)


def test_purchase_suggestion_takes_good_values():
    make_purchase_suggestion().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('member_id', ''),
    ('member_id', 'AAAAAAAAAAAAA'),
    ('member_id', 'ab'),
    ('title_text', ''),
    ('title_text', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('suggested_on', '2026-13-01'),
    ('suggested_on', ''),
    ('status', 'unknown'),
])
def test_purchase_suggestion_refuses_bad_values(field, value):
    with pytest.raises(SuggestionsInputError):
        make_purchase_suggestion(**{field: value}).check()


def test_purchase_suggestion_row_round_trip():
    purchase_suggestion = make_purchase_suggestion()
    assert PurchaseSuggestion.from_row(purchase_suggestion.as_row()) == purchase_suggestion


def make_suggestion_vote(**changes):
    values = {'id': 'SUG-1', 'purchase_suggestion_id': 'REF-1', 'member_id': 'AB1', 'voted_on': '2026-01-05'}
    values.update(changes)
    return SuggestionVote(**values)


def test_suggestion_vote_takes_good_values():
    make_suggestion_vote().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('purchase_suggestion_id', ''),
    ('purchase_suggestion_id', 'has space'),
    ('member_id', ''),
    ('member_id', 'AAAAAAAAAAAAA'),
    ('member_id', 'ab'),
    ('voted_on', '2026-13-01'),
    ('voted_on', ''),
])
def test_suggestion_vote_refuses_bad_values(field, value):
    with pytest.raises(SuggestionsInputError):
        make_suggestion_vote(**{field: value}).check()


def test_suggestion_vote_row_round_trip():
    suggestion_vote = make_suggestion_vote()
    assert SuggestionVote.from_row(suggestion_vote.as_row()) == suggestion_vote


def make_suggestion_review(**changes):
    values = {'id': 'SUG-1', 'purchase_suggestion_id': 'REF-1', 'reviewed_on': '2026-01-05', 'decision_code': 'AB1'}
    values.update(changes)
    return SuggestionReview(**values)


def test_suggestion_review_takes_good_values():
    make_suggestion_review().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('purchase_suggestion_id', ''),
    ('purchase_suggestion_id', 'has space'),
    ('reviewed_on', '2026-13-01'),
    ('reviewed_on', ''),
    ('decision_code', ''),
    ('decision_code', 'AAAAAAAAAAAAA'),
    ('decision_code', 'ab'),
])
def test_suggestion_review_refuses_bad_values(field, value):
    with pytest.raises(SuggestionsInputError):
        make_suggestion_review(**{field: value}).check()


def test_suggestion_review_row_round_trip():
    suggestion_review = make_suggestion_review()
    assert SuggestionReview.from_row(suggestion_review.as_row()) == suggestion_review


def make_suggestion_reply(**changes):
    values = {'id': 'SUG-1', 'purchase_suggestion_id': 'REF-1', 'sent_on': '2026-01-05', 'channel_code': 'AB1'}
    values.update(changes)
    return SuggestionReply(**values)


def test_suggestion_reply_takes_good_values():
    make_suggestion_reply().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('purchase_suggestion_id', ''),
    ('purchase_suggestion_id', 'has space'),
    ('sent_on', '2026-13-01'),
    ('sent_on', ''),
    ('channel_code', ''),
    ('channel_code', 'AAAAAAAAA'),
    ('channel_code', 'ab'),
])
def test_suggestion_reply_refuses_bad_values(field, value):
    with pytest.raises(SuggestionsInputError):
        make_suggestion_reply(**{field: value}).check()


def test_suggestion_reply_row_round_trip():
    suggestion_reply = make_suggestion_reply()
    assert SuggestionReply.from_row(suggestion_reply.as_row()) == suggestion_reply
