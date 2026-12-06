# Local studies

Looks after the local history collection: collections, boxes, the items inside them, reading-room requests and digitisation jobs.

The code is in `loans/localstudies/`: the records in `models.py`, the rules in `rules.py`, storage in `stores.py`, the operations in `desk.py` (`LocalstudiesDesk`) and the HTTP endpoints in `api.py`, mounted under `/localstudies`. The tables are in `sql/localstudies.sql`.

## Records

| Record | Table | Fields |
|---|---|---|
| `ArchiveCollection` | `localstudies_archive_collections` | code, title, date_range, access_code |
| `ArchiveBox` | `localstudies_archive_boxes` | archive_collection_id (a `ArchiveCollection`), box_label, store_location |
| `ArchiveItem` | `localstudies_archive_items` | archive_box_id (a `ArchiveBox`), item_label, description, fragile |
| `ReadingRoomRequest` | `localstudies_reading_room_requests` | archive_item_id (a `ArchiveItem`), member_id, requested_for, status |
| `DigitisationJob` | `localstudies_digitisation_jobs` | archive_item_id (a `ArchiveItem`), requested_on, pages, status |

## Rules

| Rule | Value | What it limits | Why |
|---|---|---|---|
| `MAX_ITEMS_PER_ARCHIVE_BOX` | 80 | `ArchiveItem` records sharing one `archive_box_id` | An archive box holds about eighty folded items before the folds start to crack. |
| `MAX_READING_ROOM_REQUESTS_PER_ITEM` | 3 | `ReadingRoomRequest` records sharing one `archive_item_id` | Fragile items are handled at most three times a season; the conservator sets this limit. |

## Status changes

`ReadingRoomRequest.status` (`READING_ROOM_REQUEST_MOVES`): requested to fetched, refused; fetched to returned_to_store; returned_to_store is final; refused is final. An item fetched from the store is always logged back in, so that nothing is left in the reading room overnight.

`DigitisationJob.status` (`DIGITISATION_JOB_MOVES`): queued to scanning; scanning to done; done is final. Jobs run in the order they were queued; the scanner team does not reorder them.

## Endpoints

| Method | Path | What it does |
|---|---|---|
| POST | `/localstudies/archive-collections` | add a archive collection |
| GET | `/localstudies/archive-collections/{id}` | one archive collection |
| GET | `/localstudies/archive-collections` | a page of archive collections |
| DELETE | `/localstudies/archive-collections/{id}` | delete a archive collection |
| POST | `/localstudies/archive-boxes` | add a archive box |
| GET | `/localstudies/archive-boxes/{id}` | one archive box |
| GET | `/localstudies/archive-boxes` | a page of archive boxes |
| GET | `/localstudies/archive-boxes/by-archive-collection-id/{id}` | the archive boxes of one archive collection |
| DELETE | `/localstudies/archive-boxes/{id}` | delete a archive box |
| POST | `/localstudies/archive-items` | add a archive item |
| GET | `/localstudies/archive-items/{id}` | one archive item |
| GET | `/localstudies/archive-items` | a page of archive items |
| GET | `/localstudies/archive-items/by-archive-box-id/{id}` | the archive items of one archive box |
| DELETE | `/localstudies/archive-items/{id}` | delete a archive item |
| POST | `/localstudies/reading-room-requests` | add a reading room request |
| GET | `/localstudies/reading-room-requests/{id}` | one reading room request |
| GET | `/localstudies/reading-room-requests` | a page of reading room requests |
| GET | `/localstudies/reading-room-requests/by-archive-item-id/{id}` | the reading room requests of one archive item |
| POST | `/localstudies/reading-room-requests/{id}/status?to=` | move to another status |
| POST | `/localstudies/digitisation-jobs` | add a digitisation job |
| GET | `/localstudies/digitisation-jobs/{id}` | one digitisation job |
| GET | `/localstudies/digitisation-jobs` | a page of digitisation jobs |
| GET | `/localstudies/digitisation-jobs/by-archive-item-id/{id}` | the digitisation jobs of one archive item |
| POST | `/localstudies/digitisation-jobs/{id}/status?to=` | move to another status |
