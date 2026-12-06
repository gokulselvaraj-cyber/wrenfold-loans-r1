# Book clubs

Supports the book clubs that meet in branches: the clubs, the sets of copies they read, bookings of a set, the clubs' meetings and notes of damage found when a set comes back.

The code is in `loans/bookclubs/`: the records in `models.py`, the rules in `rules.py`, storage in `stores.py`, the operations in `desk.py` (`BookclubsDesk`) and the HTTP endpoints in `api.py`, mounted under `/bookclubs`. The tables are in `sql/bookclubs.sql`.

It checks ids against [branches](branches.md) (`BranchesDesk`), [catalogue](catalogue.md) (`CatalogueDesk`).

## Records

| Record | Table | Fields |
|---|---|---|
| `BookClub` | `bookclubs_book_clubs` | code, label, branch_id (a `Branch`), meets_weekday |
| `BookSet` | `bookclubs_book_sets` | set_code, edition_id (a `Edition`), copies |
| `SetBooking` | `bookclubs_set_bookings` | book_set_id (a `BookSet`), book_club_id (a `BookClub`), starts_on, ends_on, status |
| `ClubMeeting` | `bookclubs_club_meetings` | book_club_id (a `BookClub`), met_on, attendees |
| `SetDamageNote` | `bookclubs_set_damage_notes` | book_set_id (a `BookSet`), noted_on, copies_affected |

## Rules

| Rule | Value | What it limits | Why |
|---|---|---|---|
| `MAX_SET_BOOKING_DAYS` | 56 | days from `SetBooking.starts_on` to `ends_on` | Clubs meet about once a month; eight weeks covers two meetings, after which the set goes to the next club on the list. |
| `MAX_COPIES_PER_BOOK_SET` | 15 | `BookSet.copies`, highest value | A set holds fifteen copies, which fits one carrier bag and the largest club; bigger clubs book two sets. |

## Status changes

`SetBooking.status` (`SET_BOOKING_MOVES`): requested to out, cancelled; out to back; back is final; cancelled is final. A set that has gone out must come back before it is booked again, so damage notes always belong to one booking.

## Endpoints

| Method | Path | What it does |
|---|---|---|
| POST | `/bookclubs/book-clubs` | add a book club |
| GET | `/bookclubs/book-clubs/{id}` | one book club |
| GET | `/bookclubs/book-clubs` | a page of book clubs |
| GET | `/bookclubs/book-clubs/by-branch-id/{id}` | the book clubs of one branch |
| DELETE | `/bookclubs/book-clubs/{id}` | delete a book club |
| POST | `/bookclubs/book-sets` | add a book set |
| GET | `/bookclubs/book-sets/{id}` | one book set |
| GET | `/bookclubs/book-sets` | a page of book sets |
| GET | `/bookclubs/book-sets/by-edition-id/{id}` | the book sets of one edition |
| DELETE | `/bookclubs/book-sets/{id}` | delete a book set |
| POST | `/bookclubs/set-bookings` | add a set booking |
| GET | `/bookclubs/set-bookings/{id}` | one set booking |
| GET | `/bookclubs/set-bookings` | a page of set bookings |
| GET | `/bookclubs/set-bookings/by-book-set-id/{id}` | the set bookings of one book set |
| GET | `/bookclubs/set-bookings/by-book-club-id/{id}` | the set bookings of one book club |
| POST | `/bookclubs/set-bookings/{id}/status?to=` | move to another status |
| POST | `/bookclubs/club-meetings` | add a club meeting |
| GET | `/bookclubs/club-meetings/{id}` | one club meeting |
| GET | `/bookclubs/club-meetings` | a page of club meetings |
| GET | `/bookclubs/club-meetings/by-book-club-id/{id}` | the club meetings of one book club |
| DELETE | `/bookclubs/club-meetings/{id}` | delete a club meeting |
| POST | `/bookclubs/set-damage-notes` | add a set damage note |
| GET | `/bookclubs/set-damage-notes/{id}` | one set damage note |
| GET | `/bookclubs/set-damage-notes` | a page of set damage notes |
| GET | `/bookclubs/set-damage-notes/by-book-set-id/{id}` | the set damage notes of one book set |
| DELETE | `/bookclubs/set-damage-notes/{id}` | delete a set damage note |
