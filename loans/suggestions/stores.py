"""Storage of stock suggestions in the branch database (tables in sql/suggestions.sql)."""
from loans.suggestions.models import PurchaseSuggestion, SuggestionVote, SuggestionReview, SuggestionReply
from loans.storage import branch_db


class PurchaseSuggestionStore:
    """PurchaseSuggestion records in table suggestions_purchase_suggestions."""

    def add(self, purchase_suggestion: PurchaseSuggestion) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO suggestions_purchase_suggestions (id, member_id, title_text, suggested_on, status) "
                "VALUES (?, ?, ?, ?, ?)",
                purchase_suggestion.as_row(),
            )

    def get(self, purchase_suggestion_id: str) -> PurchaseSuggestion | None:
        with branch_db() as db:
            row = db.execute("SELECT id, member_id, title_text, suggested_on, status FROM suggestions_purchase_suggestions WHERE id = ?", (purchase_suggestion_id,)).fetchone()
        return PurchaseSuggestion.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[PurchaseSuggestion]:
        with branch_db() as db:
            rows = db.execute("SELECT id, member_id, title_text, suggested_on, status FROM suggestions_purchase_suggestions ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [PurchaseSuggestion.from_row(r) for r in rows]

    def by_member_id(self, value: str) -> list[PurchaseSuggestion]:
        with branch_db() as db:
            rows = db.execute("SELECT id, member_id, title_text, suggested_on, status FROM suggestions_purchase_suggestions WHERE member_id = ? ORDER BY id", (value,)).fetchall()
        return [PurchaseSuggestion.from_row(r) for r in rows]

    def in_status(self, status: str) -> list[PurchaseSuggestion]:
        with branch_db() as db:
            rows = db.execute("SELECT id, member_id, title_text, suggested_on, status FROM suggestions_purchase_suggestions WHERE status = ? ORDER BY id", (status,)).fetchall()
        return [PurchaseSuggestion.from_row(r) for r in rows]

    def set_status(self, purchase_suggestion_id: str, status: str) -> None:
        with branch_db() as db:
            db.execute("UPDATE suggestions_purchase_suggestions SET status = ? WHERE id = ?", (status, purchase_suggestion_id))


class SuggestionVoteStore:
    """SuggestionVote records in table suggestions_suggestion_votes."""

    def add(self, suggestion_vote: SuggestionVote) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO suggestions_suggestion_votes (id, purchase_suggestion_id, member_id, voted_on) "
                "VALUES (?, ?, ?, ?)",
                suggestion_vote.as_row(),
            )

    def get(self, suggestion_vote_id: str) -> SuggestionVote | None:
        with branch_db() as db:
            row = db.execute("SELECT id, purchase_suggestion_id, member_id, voted_on FROM suggestions_suggestion_votes WHERE id = ?", (suggestion_vote_id,)).fetchone()
        return SuggestionVote.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[SuggestionVote]:
        with branch_db() as db:
            rows = db.execute("SELECT id, purchase_suggestion_id, member_id, voted_on FROM suggestions_suggestion_votes ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [SuggestionVote.from_row(r) for r in rows]

    def by_purchase_suggestion_id(self, value: str) -> list[SuggestionVote]:
        with branch_db() as db:
            rows = db.execute("SELECT id, purchase_suggestion_id, member_id, voted_on FROM suggestions_suggestion_votes WHERE purchase_suggestion_id = ? ORDER BY id", (value,)).fetchall()
        return [SuggestionVote.from_row(r) for r in rows]

    def remove(self, suggestion_vote_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM suggestions_suggestion_votes WHERE id = ?", (suggestion_vote_id,))


class SuggestionReviewStore:
    """SuggestionReview records in table suggestions_suggestion_reviews."""

    def add(self, suggestion_review: SuggestionReview) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO suggestions_suggestion_reviews (id, purchase_suggestion_id, reviewed_on, decision_code) "
                "VALUES (?, ?, ?, ?)",
                suggestion_review.as_row(),
            )

    def get(self, suggestion_review_id: str) -> SuggestionReview | None:
        with branch_db() as db:
            row = db.execute("SELECT id, purchase_suggestion_id, reviewed_on, decision_code FROM suggestions_suggestion_reviews WHERE id = ?", (suggestion_review_id,)).fetchone()
        return SuggestionReview.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[SuggestionReview]:
        with branch_db() as db:
            rows = db.execute("SELECT id, purchase_suggestion_id, reviewed_on, decision_code FROM suggestions_suggestion_reviews ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [SuggestionReview.from_row(r) for r in rows]

    def by_purchase_suggestion_id(self, value: str) -> list[SuggestionReview]:
        with branch_db() as db:
            rows = db.execute("SELECT id, purchase_suggestion_id, reviewed_on, decision_code FROM suggestions_suggestion_reviews WHERE purchase_suggestion_id = ? ORDER BY id", (value,)).fetchall()
        return [SuggestionReview.from_row(r) for r in rows]

    def remove(self, suggestion_review_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM suggestions_suggestion_reviews WHERE id = ?", (suggestion_review_id,))


class SuggestionReplyStore:
    """SuggestionReply records in table suggestions_suggestion_replies."""

    def add(self, suggestion_reply: SuggestionReply) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO suggestions_suggestion_replies (id, purchase_suggestion_id, sent_on, channel_code) "
                "VALUES (?, ?, ?, ?)",
                suggestion_reply.as_row(),
            )

    def get(self, suggestion_reply_id: str) -> SuggestionReply | None:
        with branch_db() as db:
            row = db.execute("SELECT id, purchase_suggestion_id, sent_on, channel_code FROM suggestions_suggestion_replies WHERE id = ?", (suggestion_reply_id,)).fetchone()
        return SuggestionReply.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[SuggestionReply]:
        with branch_db() as db:
            rows = db.execute("SELECT id, purchase_suggestion_id, sent_on, channel_code FROM suggestions_suggestion_replies ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [SuggestionReply.from_row(r) for r in rows]

    def by_purchase_suggestion_id(self, value: str) -> list[SuggestionReply]:
        with branch_db() as db:
            rows = db.execute("SELECT id, purchase_suggestion_id, sent_on, channel_code FROM suggestions_suggestion_replies WHERE purchase_suggestion_id = ? ORDER BY id", (value,)).fetchall()
        return [SuggestionReply.from_row(r) for r in rows]

    def remove(self, suggestion_reply_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM suggestions_suggestion_replies WHERE id = ?", (suggestion_reply_id,))
