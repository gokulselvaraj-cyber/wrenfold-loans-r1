# Facilities

Keeps the buildings running: buildings, the assets in them, fault reports, service contracts and safety inspections.

The code is in `loans/facilities/`: the records in `models.py`, the rules in `rules.py`, storage in `stores.py`, the operations in `desk.py` (`FacilitiesDesk`) and the HTTP endpoints in `api.py`, mounted under `/facilities`. The tables are in `sql/facilities.sql`.

It checks ids against [branches](branches.md) (`BranchesDesk`).

## Records

| Record | Table | Fields |
|---|---|---|
| `Building` | `facilities_buildings` | branch_id (a `Branch`), label, built_year, listed |
| `BuildingAsset` | `facilities_building_assets` | building_id (a `Building`), asset_tag, kind_code, installed_on |
| `FaultReport` | `facilities_fault_reports` | building_asset_id (a `BuildingAsset`), reported_on, priority, status |
| `ServiceContract` | `facilities_service_contracts` | contractor_code, kind_code, starts_on, ends_on, annual_pence |
| `SafetyInspection` | `facilities_safety_inspections` | building_id (a `Building`), inspected_on, kind_code, passed |

## Rules

| Rule | Value | What it limits | Why |
|---|---|---|---|
| `MAX_CONTRACT_DAYS` | 1,827 | days from `ServiceContract.starts_on` to `ends_on` | Council procurement rules allow a service contract of at most five years (1,827 days) before it is tendered again. |

## Status changes

`FaultReport.status` (`FAULT_REPORT_MOVES`): reported to assigned, closed; assigned to fixed; fixed to closed; closed is final. A fault is closed only after the fix is confirmed by the branch, so that repeat faults show up against the same asset.

## Endpoints

| Method | Path | What it does |
|---|---|---|
| POST | `/facilities/buildings` | add a building |
| GET | `/facilities/buildings/{id}` | one building |
| GET | `/facilities/buildings` | a page of buildings |
| GET | `/facilities/buildings/by-branch-id/{id}` | the buildings of one branch |
| DELETE | `/facilities/buildings/{id}` | delete a building |
| POST | `/facilities/building-assets` | add a building asset |
| GET | `/facilities/building-assets/{id}` | one building asset |
| GET | `/facilities/building-assets` | a page of building assets |
| GET | `/facilities/building-assets/by-building-id/{id}` | the building assets of one building |
| DELETE | `/facilities/building-assets/{id}` | delete a building asset |
| POST | `/facilities/fault-reports` | add a fault report |
| GET | `/facilities/fault-reports/{id}` | one fault report |
| GET | `/facilities/fault-reports` | a page of fault reports |
| GET | `/facilities/fault-reports/by-building-asset-id/{id}` | the fault reports of one building asset |
| POST | `/facilities/fault-reports/{id}/status?to=` | move to another status |
| POST | `/facilities/service-contracts` | add a service contract |
| GET | `/facilities/service-contracts/{id}` | one service contract |
| GET | `/facilities/service-contracts` | a page of service contracts |
| DELETE | `/facilities/service-contracts/{id}` | delete a service contract |
| POST | `/facilities/safety-inspections` | add a safety inspection |
| GET | `/facilities/safety-inspections/{id}` | one safety inspection |
| GET | `/facilities/safety-inspections` | a page of safety inspections |
| GET | `/facilities/safety-inspections/by-building-id/{id}` | the safety inspections of one building |
| DELETE | `/facilities/safety-inspections/{id}` | delete a safety inspection |
