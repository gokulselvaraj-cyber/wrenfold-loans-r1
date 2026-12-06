# Branches

Describes the places the service runs from: branches, their opening sessions, planned closures, the counters inside them and the mobile library's stops.

The code is in `loans/branches/`: the records in `models.py`, the rules in `rules.py`, storage in `stores.py`, the operations in `desk.py` (`BranchesDesk`) and the HTTP endpoints in `api.py`, mounted under `/branches`. The tables are in `sql/branches.sql`.

## Records

| Record | Table | Fields |
|---|---|---|
| `Branch` | `branches_branches` | code, name, region_code, opened_on, floor_area_m2 |
| `OpeningSession` | `branches_opening_sessions` | branch_id (a `Branch`), weekday, opens_at, closes_at |
| `Closure` | `branches_closures` | branch_id (a `Branch`), starts_on, ends_on, reason_code |
| `ServiceCounter` | `branches_service_counters` | branch_id (a `Branch`), label, self_service |
| `MobileStop` | `branches_mobile_stops` | route_code, stop_label, weekday, arrives_at, minutes_parked |

## Rules

| Rule | Value | What it limits | Why |
|---|---|---|---|
| `MAX_SESSIONS_PER_BRANCH` | 14 | `OpeningSession` records sharing one `branch_id` | Fourteen sessions is a morning and an afternoon session on each day of the week, the most any branch's staffing agreement allows. |
| `MAX_PLANNED_CLOSURE_DAYS` | 28 | days from `Closure.starts_on` to `ends_on` | A planned closure longer than four weeks needs a council decision and a public notice, so it is not entered here. |
| `MAX_MOBILE_STOP_MINUTES` | 180 | `MobileStop.minutes_parked`, highest value | The mobile library's parking permits allow three hours at one stop. |

## Endpoints

| Method | Path | What it does |
|---|---|---|
| POST | `/branches/branches` | add a branch |
| GET | `/branches/branches/{id}` | one branch |
| GET | `/branches/branches` | a page of branches |
| DELETE | `/branches/branches/{id}` | delete a branch |
| POST | `/branches/opening-sessions` | add a opening session |
| GET | `/branches/opening-sessions/{id}` | one opening session |
| GET | `/branches/opening-sessions` | a page of opening sessions |
| GET | `/branches/opening-sessions/by-branch-id/{id}` | the opening sessions of one branch |
| DELETE | `/branches/opening-sessions/{id}` | delete a opening session |
| POST | `/branches/closures` | add a closure |
| GET | `/branches/closures/{id}` | one closure |
| GET | `/branches/closures` | a page of closures |
| GET | `/branches/closures/by-branch-id/{id}` | the closures of one branch |
| DELETE | `/branches/closures/{id}` | delete a closure |
| POST | `/branches/service-counters` | add a service counter |
| GET | `/branches/service-counters/{id}` | one service counter |
| GET | `/branches/service-counters` | a page of service counters |
| GET | `/branches/service-counters/by-branch-id/{id}` | the service counters of one branch |
| DELETE | `/branches/service-counters/{id}` | delete a service counter |
| POST | `/branches/mobile-stops` | add a mobile stop |
| GET | `/branches/mobile-stops/{id}` | one mobile stop |
| GET | `/branches/mobile-stops` | a page of mobile stops |
| DELETE | `/branches/mobile-stops/{id}` | delete a mobile stop |
