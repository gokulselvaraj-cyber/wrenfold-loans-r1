"""What the desks can do with stock suggestions; every change is checked against its rules first."""
from loans.suggestions.errors import SuggestionsNotFound
from loans.suggestions.models import PurchaseSuggestion, SuggestionVote, SuggestionReview, SuggestionReply
from loans.suggestions.rules import check_max_open_suggestions_per_member, check_purchase_suggestion_move
from loans.suggestions.stores import PurchaseSuggestionStore, SuggestionVoteStore, SuggestionReviewStore, SuggestionReplyStore


class SuggestionsDesk:
    """Operations on stock suggestions."""

    def __init__(self) -> None:
        self.purchase_suggestions = PurchaseSuggestionStore()
        self.suggestion_votes = SuggestionVoteStore()
        self.suggestion_reviews = SuggestionReviewStore()
        self.suggestion_replies = SuggestionReplyStore()

    def add_purchase_suggestion(self, purchase_suggestion: PurchaseSuggestion) -> PurchaseSuggestion:
        """Check and store a new purchase suggestion."""
        purchase_suggestion.check()
        counted = [x for x in self.purchase_suggestions.by_member_id(purchase_suggestion.member_id) if x.status in ('new', 'reviewed',)]
        check_max_open_suggestions_per_member(len(counted))
        self.purchase_suggestions.add(purchase_suggestion)
        return purchase_suggestion

    def find_purchase_suggestion(self, purchase_suggestion_id: str) -> PurchaseSuggestion:
        """The purchase suggestion with this id."""
        purchase_suggestion = self.purchase_suggestions.get(purchase_suggestion_id)
        if purchase_suggestion is None:
            raise SuggestionsNotFound("purchase suggestion", purchase_suggestion_id)
        return purchase_suggestion

    def list_purchase_suggestions(self, limit: int = 100, offset: int = 0) -> list[PurchaseSuggestion]:
        """One page of purchase suggestions, in id order."""
        return self.purchase_suggestions.page(limit, offset)

    def move_purchase_suggestion(self, purchase_suggestion_id: str, wanted: str) -> PurchaseSuggestion:
        """Move a purchase suggestion to another status, if the move is allowed."""
        purchase_suggestion = self.find_purchase_suggestion(purchase_suggestion_id)
        check_purchase_suggestion_move(purchase_suggestion.status, wanted)
        self.purchase_suggestions.set_status(purchase_suggestion_id, wanted)
        purchase_suggestion.status = wanted
        return purchase_suggestion

    def add_suggestion_vote(self, suggestion_vote: SuggestionVote) -> SuggestionVote:
        """Check and store a new suggestion vote."""
        suggestion_vote.check()
        self.find_purchase_suggestion(suggestion_vote.purchase_suggestion_id)
        self.suggestion_votes.add(suggestion_vote)
        return suggestion_vote

    def find_suggestion_vote(self, suggestion_vote_id: str) -> SuggestionVote:
        """The suggestion vote with this id."""
        suggestion_vote = self.suggestion_votes.get(suggestion_vote_id)
        if suggestion_vote is None:
            raise SuggestionsNotFound("suggestion vote", suggestion_vote_id)
        return suggestion_vote

    def list_suggestion_votes(self, limit: int = 100, offset: int = 0) -> list[SuggestionVote]:
        """One page of suggestion votes, in id order."""
        return self.suggestion_votes.page(limit, offset)

    def suggestion_votes_for_purchase_suggestion_id(self, value: str) -> list[SuggestionVote]:
        """The suggestion votes whose purchase_suggestion_id is the given id."""
        return self.suggestion_votes.by_purchase_suggestion_id(value)

    def remove_suggestion_vote(self, suggestion_vote_id: str) -> None:
        """Delete a suggestion vote that exists."""
        self.find_suggestion_vote(suggestion_vote_id)
        self.suggestion_votes.remove(suggestion_vote_id)

    def add_suggestion_review(self, suggestion_review: SuggestionReview) -> SuggestionReview:
        """Check and store a new suggestion review."""
        suggestion_review.check()
        self.find_purchase_suggestion(suggestion_review.purchase_suggestion_id)
        self.suggestion_reviews.add(suggestion_review)
        return suggestion_review

    def find_suggestion_review(self, suggestion_review_id: str) -> SuggestionReview:
        """The suggestion review with this id."""
        suggestion_review = self.suggestion_reviews.get(suggestion_review_id)
        if suggestion_review is None:
            raise SuggestionsNotFound("suggestion review", suggestion_review_id)
        return suggestion_review

    def list_suggestion_reviews(self, limit: int = 100, offset: int = 0) -> list[SuggestionReview]:
        """One page of suggestion reviews, in id order."""
        return self.suggestion_reviews.page(limit, offset)

    def suggestion_reviews_for_purchase_suggestion_id(self, value: str) -> list[SuggestionReview]:
        """The suggestion reviews whose purchase_suggestion_id is the given id."""
        return self.suggestion_reviews.by_purchase_suggestion_id(value)

    def remove_suggestion_review(self, suggestion_review_id: str) -> None:
        """Delete a suggestion review that exists."""
        self.find_suggestion_review(suggestion_review_id)
        self.suggestion_reviews.remove(suggestion_review_id)

    def add_suggestion_reply(self, suggestion_reply: SuggestionReply) -> SuggestionReply:
        """Check and store a new suggestion reply."""
        suggestion_reply.check()
        self.find_purchase_suggestion(suggestion_reply.purchase_suggestion_id)
        self.suggestion_replies.add(suggestion_reply)
        return suggestion_reply

    def find_suggestion_reply(self, suggestion_reply_id: str) -> SuggestionReply:
        """The suggestion reply with this id."""
        suggestion_reply = self.suggestion_replies.get(suggestion_reply_id)
        if suggestion_reply is None:
            raise SuggestionsNotFound("suggestion reply", suggestion_reply_id)
        return suggestion_reply

    def list_suggestion_replies(self, limit: int = 100, offset: int = 0) -> list[SuggestionReply]:
        """One page of suggestion replies, in id order."""
        return self.suggestion_replies.page(limit, offset)

    def suggestion_replies_for_purchase_suggestion_id(self, value: str) -> list[SuggestionReply]:
        """The suggestion replies whose purchase_suggestion_id is the given id."""
        return self.suggestion_replies.by_purchase_suggestion_id(value)

    def remove_suggestion_reply(self, suggestion_reply_id: str) -> None:
        """Delete a suggestion reply that exists."""
        self.find_suggestion_reply(suggestion_reply_id)
        self.suggestion_replies.remove(suggestion_reply_id)
