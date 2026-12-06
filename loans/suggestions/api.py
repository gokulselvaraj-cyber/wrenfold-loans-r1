"""HTTP endpoints of stock suggestions, mounted under /suggestions by loans/app.py."""
from dataclasses import asdict

from fastapi import APIRouter, HTTPException

from loans.suggestions.desk import SuggestionsDesk
from loans.suggestions.errors import SuggestionsInputError, SuggestionsNotFound, SuggestionsRuleBroken
from loans.suggestions.models import PurchaseSuggestion, SuggestionVote, SuggestionReview, SuggestionReply

router = APIRouter()
desk = SuggestionsDesk()


@router.post("/purchase-suggestions", status_code=201)
def create_purchase_suggestion(body: dict) -> dict:
    """Add a purchase suggestion from the fields in the request body."""
    try:
        purchase_suggestion = desk.add_purchase_suggestion(PurchaseSuggestion(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (SuggestionsInputError, SuggestionsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except SuggestionsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(purchase_suggestion)


@router.get("/purchase-suggestions/{purchase_suggestion_id}")
def read_purchase_suggestion(purchase_suggestion_id: str) -> dict:
    """One purchase suggestion by id."""
    try:
        return asdict(desk.find_purchase_suggestion(purchase_suggestion_id))
    except SuggestionsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/purchase-suggestions")
def browse_purchase_suggestions(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of purchase suggestions."""
    return [asdict(x) for x in desk.list_purchase_suggestions(min(limit, 500), max(offset, 0))]


@router.post("/purchase-suggestions/{purchase_suggestion_id}/status")
def change_purchase_suggestion_status(purchase_suggestion_id: str, to: str) -> dict:
    """Move a purchase suggestion to another status."""
    try:
        return asdict(desk.move_purchase_suggestion(purchase_suggestion_id, to))
    except SuggestionsRuleBroken as err:
        raise HTTPException(status_code=409, detail=str(err)) from err
    except SuggestionsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/suggestion-votes", status_code=201)
def create_suggestion_vote(body: dict) -> dict:
    """Add a suggestion vote from the fields in the request body."""
    try:
        suggestion_vote = desk.add_suggestion_vote(SuggestionVote(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (SuggestionsInputError, SuggestionsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except SuggestionsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(suggestion_vote)


@router.get("/suggestion-votes/{suggestion_vote_id}")
def read_suggestion_vote(suggestion_vote_id: str) -> dict:
    """One suggestion vote by id."""
    try:
        return asdict(desk.find_suggestion_vote(suggestion_vote_id))
    except SuggestionsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/suggestion-votes")
def browse_suggestion_votes(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of suggestion votes."""
    return [asdict(x) for x in desk.list_suggestion_votes(min(limit, 500), max(offset, 0))]


@router.get("/suggestion-votes/by-purchase-suggestion-id/{value}")
def suggestion_votes_by_purchase_suggestion_id(value: str) -> list[dict]:
    """The suggestion votes that point at one purchase suggestion."""
    return [asdict(x) for x in desk.suggestion_votes_for_purchase_suggestion_id(value)]


@router.delete("/suggestion-votes/{suggestion_vote_id}", status_code=204)
def delete_suggestion_vote(suggestion_vote_id: str) -> None:
    """Delete a suggestion vote."""
    try:
        desk.remove_suggestion_vote(suggestion_vote_id)
    except SuggestionsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/suggestion-reviews", status_code=201)
def create_suggestion_review(body: dict) -> dict:
    """Add a suggestion review from the fields in the request body."""
    try:
        suggestion_review = desk.add_suggestion_review(SuggestionReview(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (SuggestionsInputError, SuggestionsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except SuggestionsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(suggestion_review)


@router.get("/suggestion-reviews/{suggestion_review_id}")
def read_suggestion_review(suggestion_review_id: str) -> dict:
    """One suggestion review by id."""
    try:
        return asdict(desk.find_suggestion_review(suggestion_review_id))
    except SuggestionsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/suggestion-reviews")
def browse_suggestion_reviews(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of suggestion reviews."""
    return [asdict(x) for x in desk.list_suggestion_reviews(min(limit, 500), max(offset, 0))]


@router.get("/suggestion-reviews/by-purchase-suggestion-id/{value}")
def suggestion_reviews_by_purchase_suggestion_id(value: str) -> list[dict]:
    """The suggestion reviews that point at one purchase suggestion."""
    return [asdict(x) for x in desk.suggestion_reviews_for_purchase_suggestion_id(value)]


@router.delete("/suggestion-reviews/{suggestion_review_id}", status_code=204)
def delete_suggestion_review(suggestion_review_id: str) -> None:
    """Delete a suggestion review."""
    try:
        desk.remove_suggestion_review(suggestion_review_id)
    except SuggestionsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/suggestion-replies", status_code=201)
def create_suggestion_reply(body: dict) -> dict:
    """Add a suggestion reply from the fields in the request body."""
    try:
        suggestion_reply = desk.add_suggestion_reply(SuggestionReply(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (SuggestionsInputError, SuggestionsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except SuggestionsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(suggestion_reply)


@router.get("/suggestion-replies/{suggestion_reply_id}")
def read_suggestion_reply(suggestion_reply_id: str) -> dict:
    """One suggestion reply by id."""
    try:
        return asdict(desk.find_suggestion_reply(suggestion_reply_id))
    except SuggestionsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/suggestion-replies")
def browse_suggestion_replies(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of suggestion replies."""
    return [asdict(x) for x in desk.list_suggestion_replies(min(limit, 500), max(offset, 0))]


@router.get("/suggestion-replies/by-purchase-suggestion-id/{value}")
def suggestion_replies_by_purchase_suggestion_id(value: str) -> list[dict]:
    """The suggestion replies that point at one purchase suggestion."""
    return [asdict(x) for x in desk.suggestion_replies_for_purchase_suggestion_id(value)]


@router.delete("/suggestion-replies/{suggestion_reply_id}", status_code=204)
def delete_suggestion_reply(suggestion_reply_id: str) -> None:
    """Delete a suggestion reply."""
    try:
        desk.remove_suggestion_reply(suggestion_reply_id)
    except SuggestionsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
