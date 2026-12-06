# Stock suggestions

Lets members suggest items to buy: the suggestions, votes for them, the stock team's reviews and the replies sent back.

The code is in `loans/suggestions/`: the records in `models.py`, the rules in `rules.py`, storage in `stores.py`, the operations in `desk.py` (`SuggestionsDesk`) and the HTTP endpoints in `api.py`, mounted under `/suggestions`. The tables are in `sql/suggestions.sql`.

## Records

| Record | Table | Fields |
|---|---|---|
| `PurchaseSuggestion` | `suggestions_purchase_suggestions` | member_id, title_text, suggested_on, status |
| `SuggestionVote` | `suggestions_suggestion_votes` | purchase_suggestion_id (a `PurchaseSuggestion`), member_id, voted_on |
| `SuggestionReview` | `suggestions_suggestion_reviews` | purchase_suggestion_id (a `PurchaseSuggestion`), reviewed_on, decision_code |
| `SuggestionReply` | `suggestions_suggestion_replies` | purchase_suggestion_id (a `PurchaseSuggestion`), sent_on, channel_code |

## Rules

| Rule | Value | What it limits | Why |
|---|---|---|---|
| `MAX_OPEN_SUGGESTIONS_PER_MEMBER` | 5 | `PurchaseSuggestion` records sharing one `member_id` (new or reviewed only) | Five suggestions per member keeps the review queue fair between members. |

## Status changes

`PurchaseSuggestion.status` (`PURCHASE_SUGGESTION_MOVES`): new to reviewed; reviewed to bought, declined; bought is final; declined is final. Every suggestion is reviewed before it is bought or declined, so that each member gets a reply with the reason.

## Endpoints

| Method | Path | What it does |
|---|---|---|
| POST | `/suggestions/purchase-suggestions` | add a purchase suggestion |
| GET | `/suggestions/purchase-suggestions/{id}` | one purchase suggestion |
| GET | `/suggestions/purchase-suggestions` | a page of purchase suggestions |
| POST | `/suggestions/purchase-suggestions/{id}/status?to=` | move to another status |
| POST | `/suggestions/suggestion-votes` | add a suggestion vote |
| GET | `/suggestions/suggestion-votes/{id}` | one suggestion vote |
| GET | `/suggestions/suggestion-votes` | a page of suggestion votes |
| GET | `/suggestions/suggestion-votes/by-purchase-suggestion-id/{id}` | the suggestion votes of one purchase suggestion |
| DELETE | `/suggestions/suggestion-votes/{id}` | delete a suggestion vote |
| POST | `/suggestions/suggestion-reviews` | add a suggestion review |
| GET | `/suggestions/suggestion-reviews/{id}` | one suggestion review |
| GET | `/suggestions/suggestion-reviews` | a page of suggestion reviews |
| GET | `/suggestions/suggestion-reviews/by-purchase-suggestion-id/{id}` | the suggestion reviews of one purchase suggestion |
| DELETE | `/suggestions/suggestion-reviews/{id}` | delete a suggestion review |
| POST | `/suggestions/suggestion-replies` | add a suggestion reply |
| GET | `/suggestions/suggestion-replies/{id}` | one suggestion reply |
| GET | `/suggestions/suggestion-replies` | a page of suggestion replies |
| GET | `/suggestions/suggestion-replies/by-purchase-suggestion-id/{id}` | the suggestion replies of one purchase suggestion |
| DELETE | `/suggestions/suggestion-replies/{id}` | delete a suggestion reply |
