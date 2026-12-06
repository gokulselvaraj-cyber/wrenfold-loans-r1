"""Rules of stock suggestions; the reason for each value is in docs/domains/suggestions.md."""

from loans.suggestions.errors import SuggestionsRuleBroken

MAX_OPEN_SUGGESTIONS_PER_MEMBER = 5

PURCHASE_SUGGESTION_MOVES = {
    'new': ('reviewed',),
    'reviewed': ('bought', 'declined'),
    'bought': (),
    'declined': (),
}


def check_max_open_suggestions_per_member(already: int) -> None:
    """At most MAX_OPEN_SUGGESTIONS_PER_MEMBER purchase suggestion records may share one member_id."""
    if already >= MAX_OPEN_SUGGESTIONS_PER_MEMBER:
        raise SuggestionsRuleBroken("MAX_OPEN_SUGGESTIONS_PER_MEMBER", f"at most {MAX_OPEN_SUGGESTIONS_PER_MEMBER} per member_id")


def check_purchase_suggestion_move(current: str, wanted: str) -> None:
    """A purchase suggestion moves only along PURCHASE_SUGGESTION_MOVES."""
    if wanted not in PURCHASE_SUGGESTION_MOVES.get(current, ()):
        raise SuggestionsRuleBroken("PURCHASE_SUGGESTION_MOVES", f"cannot move from {current} to {wanted}")
