# Membership

Records who may borrow: membership categories, each person's membership and library cards, the adult linked to a child's membership and how each member likes to be contacted.

The code is in `loans/membership/`: the records in `models.py`, the rules in `rules.py`, storage in `stores.py`, the operations in `desk.py` (`MembershipDesk`) and the HTTP endpoints in `api.py`, mounted under `/membership`. The tables are in `sql/membership.sql`.

## Records

| Record | Table | Fields |
|---|---|---|
| `MemberCategory` | `membership_member_categories` | code, label, item_allowance, minimum_age |
| `Membership` | `membership_memberships` | member_id, category_id (a `MemberCategory`), home_branch, started_on, expires_on, status |
| `LibraryCard` | `membership_library_cards` | membership_id (a `Membership`), barcode, issued_on, status |
| `GuardianLink` | `membership_guardian_links` | membership_id (a `Membership`), guardian_member_id, relation_code, linked_on |
| `ContactPreference` | `membership_contact_preferences` | membership_id (a `Membership`), channel_code, language_code, opted_in |

## Rules

| Rule | Value | What it limits | Why |
|---|---|---|---|
| `MAX_ACTIVE_CARDS_PER_MEMBERSHIP` | 2 | `LibraryCard` records sharing one `membership_id` (issued only) | Two cards lets a member keep a spare at home; the libraries stopped issuing a third after spare cards were being passed to people outside the household. |
| `MAX_MEMBERSHIP_TERM_DAYS` | 1,096 | days from `Membership.started_on` to `expires_on` | A membership runs at most three years (1,096 days including a leap day) so that every member confirms their address at least that often, as the council's records policy asks. |
| `MEMBERSHIP_LAPSE_GRACE_DAYS` | 30 | days after `Membership.expires_on` before a active record becomes lapsed | A member keeps borrowing for thirty days after expiry, long enough to renew at the next visit; after that the membership lapses until they renew. |

## Status changes

`Membership.status` (`MEMBERSHIP_MOVES`): active to suspended, lapsed, closed; suspended to active, closed; lapsed to active, closed; closed is final. A closed membership stays closed so that its history is never mixed with a new one; a person who returns joins again.

`LibraryCard.status` (`LIBRARY_CARD_MOVES`): issued to reported_lost, cancelled; reported_lost to cancelled; cancelled is final. A card reported lost cannot be used again, so that a found card in someone else's hands borrows nothing.

## Endpoints

| Method | Path | What it does |
|---|---|---|
| POST | `/membership/member-categories` | add a member category |
| GET | `/membership/member-categories/{id}` | one member category |
| GET | `/membership/member-categories` | a page of member categories |
| DELETE | `/membership/member-categories/{id}` | delete a member category |
| POST | `/membership/memberships` | add a membership |
| GET | `/membership/memberships/{id}` | one membership |
| GET | `/membership/memberships` | a page of memberships |
| GET | `/membership/memberships/by-category-id/{id}` | the memberships of one member category |
| POST | `/membership/memberships/{id}/status?to=` | move to another status |
| POST | `/membership/library-cards` | add a library card |
| GET | `/membership/library-cards/{id}` | one library card |
| GET | `/membership/library-cards` | a page of library cards |
| GET | `/membership/library-cards/by-membership-id/{id}` | the library cards of one membership |
| POST | `/membership/library-cards/{id}/status?to=` | move to another status |
| POST | `/membership/guardian-links` | add a guardian link |
| GET | `/membership/guardian-links/{id}` | one guardian link |
| GET | `/membership/guardian-links` | a page of guardian links |
| GET | `/membership/guardian-links/by-membership-id/{id}` | the guardian links of one membership |
| DELETE | `/membership/guardian-links/{id}` | delete a guardian link |
| POST | `/membership/contact-preferences` | add a contact preference |
| GET | `/membership/contact-preferences/{id}` | one contact preference |
| GET | `/membership/contact-preferences` | a page of contact preferences |
| GET | `/membership/contact-preferences/by-membership-id/{id}` | the contact preferences of one membership |
| DELETE | `/membership/contact-preferences/{id}` | delete a contact preference |

## Nightly job

`lapse_expired_memberships` in `loans/membership/jobs.py` runs at 01:10 every night. It moves each active `Membership` whose `expires_on` is more than `MEMBERSHIP_LAPSE_GRACE_DAYS` (30) days old to lapsed, through `MembershipDesk.lapse_memberships`.
