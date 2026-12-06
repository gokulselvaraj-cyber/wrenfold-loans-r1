# Stocktake

Checks the shelves against the catalogue: shelf counts, their lines, the differences found, copies withdrawn from stock and copies sent for repair.

The code is in `loans/stocktake/`: the records in `models.py`, the rules in `rules.py`, storage in `stores.py`, the operations in `desk.py` (`StocktakeDesk`) and the HTTP endpoints in `api.py`, mounted under `/stocktake`. The tables are in `sql/stocktake.sql`.

It checks ids against [branches](branches.md) (`BranchesDesk`), [catalogue](catalogue.md) (`CatalogueDesk`).

## Records

| Record | Table | Fields |
|---|---|---|
| `ShelfCount` | `stocktake_shelf_counts` | branch_id (a `Branch`), started_on, status, finished_on (optional) |
| `ShelfCountLine` | `stocktake_shelf_count_lines` | shelf_count_id (a `ShelfCount`), shelf_mark, copies_scanned |
| `CountDiscrepancy` | `stocktake_count_discrepancies` | shelf_count_id (a `ShelfCount`), copy_id (a `Copy`), kind_code |
| `CopyWithdrawal` | `stocktake_copy_withdrawals` | copy_id (a `Copy`), withdrawn_on, reason_code |
| `CopyRepair` | `stocktake_copy_repairs` | copy_id (a `Copy`), sent_on, binder_ref, returned_on (optional) |

## Rules

| Rule | Value | What it limits | Why |
|---|---|---|---|
| `MAX_COPIES_PER_SHELF_SCAN` | 1,500 | `ShelfCountLine.copies_scanned`, highest value | The longest run of shelving in any branch holds about 1,500 items; a bigger line means two scans were merged by mistake. |

## Status changes

`ShelfCount.status` (`SHELF_COUNT_MOVES`): open to closed; closed is final. A closed count is never reopened; a recount is a new count so both results stay on record.

## Endpoints

| Method | Path | What it does |
|---|---|---|
| POST | `/stocktake/shelf-counts` | add a shelf count |
| GET | `/stocktake/shelf-counts/{id}` | one shelf count |
| GET | `/stocktake/shelf-counts` | a page of shelf counts |
| GET | `/stocktake/shelf-counts/by-branch-id/{id}` | the shelf counts of one branch |
| POST | `/stocktake/shelf-counts/{id}/status?to=` | move to another status |
| POST | `/stocktake/shelf-count-lines` | add a shelf count line |
| GET | `/stocktake/shelf-count-lines/{id}` | one shelf count line |
| GET | `/stocktake/shelf-count-lines` | a page of shelf count lines |
| GET | `/stocktake/shelf-count-lines/by-shelf-count-id/{id}` | the shelf count lines of one shelf count |
| DELETE | `/stocktake/shelf-count-lines/{id}` | delete a shelf count line |
| POST | `/stocktake/count-discrepancies` | add a count discrepancy |
| GET | `/stocktake/count-discrepancies/{id}` | one count discrepancy |
| GET | `/stocktake/count-discrepancies` | a page of count discrepancies |
| GET | `/stocktake/count-discrepancies/by-shelf-count-id/{id}` | the count discrepancies of one shelf count |
| GET | `/stocktake/count-discrepancies/by-copy-id/{id}` | the count discrepancies of one copy |
| DELETE | `/stocktake/count-discrepancies/{id}` | delete a count discrepancy |
| POST | `/stocktake/copy-withdrawals` | add a copy withdrawal |
| GET | `/stocktake/copy-withdrawals/{id}` | one copy withdrawal |
| GET | `/stocktake/copy-withdrawals` | a page of copy withdrawals |
| GET | `/stocktake/copy-withdrawals/by-copy-id/{id}` | the copy withdrawals of one copy |
| DELETE | `/stocktake/copy-withdrawals/{id}` | delete a copy withdrawal |
| POST | `/stocktake/copy-repairs` | add a copy repair |
| GET | `/stocktake/copy-repairs/{id}` | one copy repair |
| GET | `/stocktake/copy-repairs` | a page of copy repairs |
| GET | `/stocktake/copy-repairs/by-copy-id/{id}` | the copy repairs of one copy |
| DELETE | `/stocktake/copy-repairs/{id}` | delete a copy repair |
