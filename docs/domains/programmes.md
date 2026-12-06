# Programmes

Runs the libraries' activities: programmes, their sessions, the bookings members make, the venues they are held in and the feedback after each session.

The code is in `loans/programmes/`: the records in `models.py`, the rules in `rules.py`, storage in `stores.py`, the operations in `desk.py` (`ProgrammesDesk`) and the HTTP endpoints in `api.py`, mounted under `/programmes`. The tables are in `sql/programmes.sql`.

It checks ids against [branches](branches.md) (`BranchesDesk`).

## Records

| Record | Table | Fields |
|---|---|---|
| `Venue` | `programmes_venues` | branch_id (a `Branch`), label, seats |
| `Programme` | `programmes_programmes` | title, audience_code, branch_id (a `Branch`), starts_on, ends_on |
| `ProgrammeSession` | `programmes_programme_sessions` | programme_id (a `Programme`), venue_id (a `Venue`), held_on, starts_at, capacity |
| `ProgrammeBooking` | `programmes_programme_bookings` | programme_session_id (a `ProgrammeSession`), member_id, booked_on, status |
| `SessionFeedback` | `programmes_session_feedback` | programme_session_id (a `ProgrammeSession`), score, comment_code (optional) |

## Rules

| Rule | Value | What it limits | Why |
|---|---|---|---|
| `MAX_BOOKINGS_PER_SESSION` | 60 | `ProgrammeBooking` records sharing one `programme_session_id` (booked or attended only) | Sixty is the largest audience the fire risk assessments allow in any branch event space. |
| `MAX_PROGRAMME_DAYS` | 120 | days from `Programme.starts_on` to `ends_on` | Programmes are planned a term at a time; anything longer is split so its funding can be reported per term. |

## Status changes

`ProgrammeBooking.status` (`PROGRAMME_BOOKING_MOVES`): booked to attended, cancelled, no_show; attended is final; cancelled is final; no_show is final. A booking ends in one recorded outcome; attendance figures for the council are counted from these outcomes.

## Endpoints

| Method | Path | What it does |
|---|---|---|
| POST | `/programmes/venues` | add a venue |
| GET | `/programmes/venues/{id}` | one venue |
| GET | `/programmes/venues` | a page of venues |
| GET | `/programmes/venues/by-branch-id/{id}` | the venues of one branch |
| DELETE | `/programmes/venues/{id}` | delete a venue |
| POST | `/programmes/programmes` | add a programme |
| GET | `/programmes/programmes/{id}` | one programme |
| GET | `/programmes/programmes` | a page of programmes |
| GET | `/programmes/programmes/by-branch-id/{id}` | the programmes of one branch |
| DELETE | `/programmes/programmes/{id}` | delete a programme |
| POST | `/programmes/programme-sessions` | add a programme session |
| GET | `/programmes/programme-sessions/{id}` | one programme session |
| GET | `/programmes/programme-sessions` | a page of programme sessions |
| GET | `/programmes/programme-sessions/by-programme-id/{id}` | the programme sessions of one programme |
| GET | `/programmes/programme-sessions/by-venue-id/{id}` | the programme sessions of one venue |
| DELETE | `/programmes/programme-sessions/{id}` | delete a programme session |
| POST | `/programmes/programme-bookings` | add a programme booking |
| GET | `/programmes/programme-bookings/{id}` | one programme booking |
| GET | `/programmes/programme-bookings` | a page of programme bookings |
| GET | `/programmes/programme-bookings/by-programme-session-id/{id}` | the programme bookings of one programme session |
| POST | `/programmes/programme-bookings/{id}/status?to=` | move to another status |
| POST | `/programmes/session-feedback` | add a session feedback |
| GET | `/programmes/session-feedback/{id}` | one session feedback |
| GET | `/programmes/session-feedback` | a page of session feedback |
| GET | `/programmes/session-feedback/by-programme-session-id/{id}` | the session feedback of one programme session |
| DELETE | `/programmes/session-feedback/{id}` | delete a session feedback |
