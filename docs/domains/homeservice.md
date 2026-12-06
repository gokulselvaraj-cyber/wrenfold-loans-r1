# Home library service

Takes books to members who cannot reach a branch: delivery routes, visits, each reader's profile, the items left at a visit and the drivers' shifts.

The code is in `loans/homeservice/`: the records in `models.py`, the rules in `rules.py`, storage in `stores.py`, the operations in `desk.py` (`HomeserviceDesk`) and the HTTP endpoints in `api.py`, mounted under `/homeservice`. The tables are in `sql/homeservice.sql`.

It checks ids against [catalogue](catalogue.md) (`CatalogueDesk`).

## Records

| Record | Table | Fields |
|---|---|---|
| `HomeRoute` | `homeservice_home_routes` | code, label, weekday |
| `HomeReaderProfile` | `homeservice_home_reader_profiles` | member_id, home_route_id (a `HomeRoute`), large_print, audio, items_per_visit |
| `HomeVisit` | `homeservice_home_visits` | home_route_id (a `HomeRoute`), home_reader_profile_id (a `HomeReaderProfile`), visit_date, status |
| `VisitItem` | `homeservice_visit_items` | home_visit_id (a `HomeVisit`), copy_id (a `Copy`) |
| `DriverShift` | `homeservice_driver_shifts` | home_route_id (a `HomeRoute`), shift_date, starts_at, stops_planned |

## Rules

| Rule | Value | What it limits | Why |
|---|---|---|---|
| `MAX_ITEMS_PER_HOME_VISIT` | 12 | `HomeReaderProfile.items_per_visit`, highest value | Twelve items fit in one delivery bag; drivers do not carry two bags to one door. |
| `MAX_STOPS_PER_DRIVER_SHIFT` | 25 | `DriverShift.stops_planned`, highest value | Twenty-five stops is what a driver can make in a shift while leaving time to talk with each reader, which is part of the service. |

## Status changes

`HomeVisit.status` (`HOME_VISIT_MOVES`): planned to made, missed; made is final; missed is final. A missed visit is recorded as missed, not moved, so that a reader who is often missed is noticed by the service manager.

## Endpoints

| Method | Path | What it does |
|---|---|---|
| POST | `/homeservice/home-routes` | add a home route |
| GET | `/homeservice/home-routes/{id}` | one home route |
| GET | `/homeservice/home-routes` | a page of home routes |
| DELETE | `/homeservice/home-routes/{id}` | delete a home route |
| POST | `/homeservice/home-reader-profiles` | add a home reader profile |
| GET | `/homeservice/home-reader-profiles/{id}` | one home reader profile |
| GET | `/homeservice/home-reader-profiles` | a page of home reader profiles |
| GET | `/homeservice/home-reader-profiles/by-home-route-id/{id}` | the home reader profiles of one home route |
| DELETE | `/homeservice/home-reader-profiles/{id}` | delete a home reader profile |
| POST | `/homeservice/home-visits` | add a home visit |
| GET | `/homeservice/home-visits/{id}` | one home visit |
| GET | `/homeservice/home-visits` | a page of home visits |
| GET | `/homeservice/home-visits/by-home-route-id/{id}` | the home visits of one home route |
| GET | `/homeservice/home-visits/by-home-reader-profile-id/{id}` | the home visits of one home reader profile |
| POST | `/homeservice/home-visits/{id}/status?to=` | move to another status |
| POST | `/homeservice/visit-items` | add a visit item |
| GET | `/homeservice/visit-items/{id}` | one visit item |
| GET | `/homeservice/visit-items` | a page of visit items |
| GET | `/homeservice/visit-items/by-home-visit-id/{id}` | the visit items of one home visit |
| GET | `/homeservice/visit-items/by-copy-id/{id}` | the visit items of one copy |
| DELETE | `/homeservice/visit-items/{id}` | delete a visit item |
| POST | `/homeservice/driver-shifts` | add a driver shift |
| GET | `/homeservice/driver-shifts/{id}` | one driver shift |
| GET | `/homeservice/driver-shifts` | a page of driver shifts |
| GET | `/homeservice/driver-shifts/by-home-route-id/{id}` | the driver shifts of one home route |
| DELETE | `/homeservice/driver-shifts/{id}` | delete a driver shift |
