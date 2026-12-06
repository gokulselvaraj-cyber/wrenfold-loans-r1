# Transfers

Moves copies between branches: a request for a copy to go elsewhere, the crates it travels in, the lines of each crate, the van runs that carry them and the receipt at the other end.

The code is in `loans/transfers/`: the records in `models.py`, the rules in `rules.py`, storage in `stores.py`, the operations in `desk.py` (`TransfersDesk`) and the HTTP endpoints in `api.py`, mounted under `/transfers`. The tables are in `sql/transfers.sql`.

It checks ids against [catalogue](catalogue.md) (`CatalogueDesk`), [branches](branches.md) (`BranchesDesk`).

## Records

| Record | Table | Fields |
|---|---|---|
| `VanRun` | `transfers_van_runs` | route_code, run_date, departs_at |
| `TransferRequest` | `transfers_transfer_requests` | copy_id (a `Copy`), from_branch_id (a `Branch`), to_branch_id (a `Branch`), requested_on, status |
| `Crate` | `transfers_crates` | label, van_run_id (a `VanRun`), from_branch_id (a `Branch`), to_branch_id (a `Branch`), sealed_on |
| `CrateLine` | `transfers_crate_lines` | crate_id (a `Crate`), transfer_request_id (a `TransferRequest`) |
| `CrateReceipt` | `transfers_crate_receipts` | crate_id (a `Crate`), received_on, lines_found |

## Rules

| Rule | Value | What it limits | Why |
|---|---|---|---|
| `MAX_LINES_PER_CRATE` | 60 | `CrateLine` records sharing one `crate_id` | A full crate weighs about 18 kg at sixty items, the most one person may lift under the manual handling assessment. |
| `TRANSFER_LAPSE_DAYS` | 14 | days after `TransferRequest.requested_on` before a requested record becomes lapsed | A request not packed within two weeks usually means the copy is not on the shelf; it lapses so that the member is offered another copy. |

## Status changes

`TransferRequest.status` (`TRANSFER_REQUEST_MOVES`): requested to packed, lapsed; packed to delivered; delivered is final; lapsed is final. A request is either packed and delivered or it lapses; a lapsed request is raised again rather than revived, so that its date shows the real wait.

## Endpoints

| Method | Path | What it does |
|---|---|---|
| POST | `/transfers/van-runs` | add a van run |
| GET | `/transfers/van-runs/{id}` | one van run |
| GET | `/transfers/van-runs` | a page of van runs |
| DELETE | `/transfers/van-runs/{id}` | delete a van run |
| POST | `/transfers/transfer-requests` | add a transfer request |
| GET | `/transfers/transfer-requests/{id}` | one transfer request |
| GET | `/transfers/transfer-requests` | a page of transfer requests |
| GET | `/transfers/transfer-requests/by-copy-id/{id}` | the transfer requests of one copy |
| GET | `/transfers/transfer-requests/by-from-branch-id/{id}` | the transfer requests of one branch |
| GET | `/transfers/transfer-requests/by-to-branch-id/{id}` | the transfer requests of one branch |
| POST | `/transfers/transfer-requests/{id}/status?to=` | move to another status |
| POST | `/transfers/crates` | add a crate |
| GET | `/transfers/crates/{id}` | one crate |
| GET | `/transfers/crates` | a page of crates |
| GET | `/transfers/crates/by-van-run-id/{id}` | the crates of one van run |
| GET | `/transfers/crates/by-from-branch-id/{id}` | the crates of one branch |
| GET | `/transfers/crates/by-to-branch-id/{id}` | the crates of one branch |
| DELETE | `/transfers/crates/{id}` | delete a crate |
| POST | `/transfers/crate-lines` | add a crate line |
| GET | `/transfers/crate-lines/{id}` | one crate line |
| GET | `/transfers/crate-lines` | a page of crate lines |
| GET | `/transfers/crate-lines/by-crate-id/{id}` | the crate lines of one crate |
| GET | `/transfers/crate-lines/by-transfer-request-id/{id}` | the crate lines of one transfer request |
| DELETE | `/transfers/crate-lines/{id}` | delete a crate line |
| POST | `/transfers/crate-receipts` | add a crate receipt |
| GET | `/transfers/crate-receipts/{id}` | one crate receipt |
| GET | `/transfers/crate-receipts` | a page of crate receipts |
| GET | `/transfers/crate-receipts/by-crate-id/{id}` | the crate receipts of one crate |
| DELETE | `/transfers/crate-receipts/{id}` | delete a crate receipt |

## Nightly job

`lapse_unpacked_transfers` in `loans/transfers/jobs.py` runs at 01:40 every night. It moves each requested `TransferRequest` whose `requested_on` is more than `TRANSFER_LAPSE_DAYS` (14) days old to lapsed, through `TransfersDesk.lapse_transfer_requests`.
