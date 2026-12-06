# Stock rotation

Keeps stock fresh across branches: rotation plans, the batches of copies moved under them and their lines, and the weeding lists of copies to take out of stock.

The code is in `loans/rotation/`: the records in `models.py`, the rules in `rules.py`, storage in `stores.py`, the operations in `desk.py` (`RotationDesk`) and the HTTP endpoints in `api.py`, mounted under `/rotation`. The tables are in `sql/rotation.sql`.

It checks ids against [branches](branches.md) (`BranchesDesk`), [catalogue](catalogue.md) (`CatalogueDesk`).

## Records

| Record | Table | Fields |
|---|---|---|
| `RotationPlan` | `rotation_rotation_plans` | label, starts_on, ends_on |
| `RotationBatch` | `rotation_rotation_batches` | rotation_plan_id (a `RotationPlan`), from_branch_id (a `Branch`), to_branch_id (a `Branch`), planned_on, status |
| `RotationLine` | `rotation_rotation_lines` | rotation_batch_id (a `RotationBatch`), copy_id (a `Copy`) |
| `WeedingList` | `rotation_weeding_lists` | branch_id (a `Branch`), prepared_on, status |
| `WeedingLine` | `rotation_weeding_lines` | weeding_list_id (a `WeedingList`), copy_id (a `Copy`), reason_code |

## Rules

| Rule | Value | What it limits | Why |
|---|---|---|---|
| `MAX_LINES_PER_ROTATION_BATCH` | 300 | `RotationLine` records sharing one `rotation_batch_id` | Three hundred items is five full crates, the space set aside for rotation on one van run. |
| `ROTATION_BATCH_LAPSE_DAYS` | 30 | days after `RotationBatch.planned_on` before a planned record becomes lapsed | A batch not sent within a month has missed its plan's window; it lapses so the next plan starts from what is really on the shelves. |

## Status changes

`RotationBatch.status` (`ROTATION_BATCH_MOVES`): planned to sent, lapsed; sent to arrived; arrived is final; lapsed is final. A batch that never left is marked lapsed rather than deleted, so the plan shows what was moved and what was not.

`WeedingList.status` (`WEEDING_LIST_MOVES`): draft to approved; approved to done; done is final. A weeding list is approved by the stock manager before any copy is taken out.

## Endpoints

| Method | Path | What it does |
|---|---|---|
| POST | `/rotation/rotation-plans` | add a rotation plan |
| GET | `/rotation/rotation-plans/{id}` | one rotation plan |
| GET | `/rotation/rotation-plans` | a page of rotation plans |
| DELETE | `/rotation/rotation-plans/{id}` | delete a rotation plan |
| POST | `/rotation/rotation-batches` | add a rotation batch |
| GET | `/rotation/rotation-batches/{id}` | one rotation batch |
| GET | `/rotation/rotation-batches` | a page of rotation batches |
| GET | `/rotation/rotation-batches/by-rotation-plan-id/{id}` | the rotation batches of one rotation plan |
| GET | `/rotation/rotation-batches/by-from-branch-id/{id}` | the rotation batches of one branch |
| GET | `/rotation/rotation-batches/by-to-branch-id/{id}` | the rotation batches of one branch |
| POST | `/rotation/rotation-batches/{id}/status?to=` | move to another status |
| POST | `/rotation/rotation-lines` | add a rotation line |
| GET | `/rotation/rotation-lines/{id}` | one rotation line |
| GET | `/rotation/rotation-lines` | a page of rotation lines |
| GET | `/rotation/rotation-lines/by-rotation-batch-id/{id}` | the rotation lines of one rotation batch |
| GET | `/rotation/rotation-lines/by-copy-id/{id}` | the rotation lines of one copy |
| DELETE | `/rotation/rotation-lines/{id}` | delete a rotation line |
| POST | `/rotation/weeding-lists` | add a weeding list |
| GET | `/rotation/weeding-lists/{id}` | one weeding list |
| GET | `/rotation/weeding-lists` | a page of weeding lists |
| GET | `/rotation/weeding-lists/by-branch-id/{id}` | the weeding lists of one branch |
| POST | `/rotation/weeding-lists/{id}/status?to=` | move to another status |
| POST | `/rotation/weeding-lines` | add a weeding line |
| GET | `/rotation/weeding-lines/{id}` | one weeding line |
| GET | `/rotation/weeding-lines` | a page of weeding lines |
| GET | `/rotation/weeding-lines/by-weeding-list-id/{id}` | the weeding lines of one weeding list |
| GET | `/rotation/weeding-lines/by-copy-id/{id}` | the weeding lines of one copy |
| DELETE | `/rotation/weeding-lines/{id}` | delete a weeding line |

## Nightly job

`lapse_unsent_rotation_batches` in `loans/rotation/jobs.py` runs at 03:05 every night. It moves each planned `RotationBatch` whose `planned_on` is more than `ROTATION_BATCH_LAPSE_DAYS` (30) days old to lapsed, through `RotationDesk.lapse_rotation_batches`.
