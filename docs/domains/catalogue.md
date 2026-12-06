# Catalogue

Holds what the libraries own: works, their editions, the physical copies on the shelves, the subject headings used to browse them and the series they belong to.

The code is in `loans/catalogue/`: the records in `models.py`, the rules in `rules.py`, storage in `stores.py`, the operations in `desk.py` (`CatalogueDesk`) and the HTTP endpoints in `api.py`, mounted under `/catalogue`. The tables are in `sql/catalogue.sql`.

## Records

| Record | Table | Fields |
|---|---|---|
| `Subject` | `catalogue_subjects` | code, label, parent_id (a `Subject`, optional) |
| `Work` | `catalogue_works` | title, author_name, subject_id (a `Subject`), first_published, language_code |
| `Series` | `catalogue_series` | name, publisher, planned_volumes |
| `Edition` | `catalogue_editions` | work_id (a `Work`), publisher, published_year, format_code, page_count, series_id (a `Series`, optional) |
| `Copy` | `catalogue_copies` | edition_id (a `Edition`), branch_code, shelf_mark, acquired_on, status |

## Rules

| Rule | Value | What it limits | Why |
|---|---|---|---|
| `MAX_COPIES_PER_EDITION` | 40 | `Copy` records sharing one `edition_id` | Forty copies covers the busiest title across all eleven branches; a higher count has only ever come from receipting the same delivery twice, so it is stopped for a person to look at. |
| `MAX_EDITION_PAGES` | 4,000 | `Edition.page_count`, highest value | No printed edition the libraries buy runs past 4,000 pages; a larger figure is a keying slip (usually an extra zero) and would break the shelf-space planner. |

## Status changes

`Copy.status` (`COPY_MOVES`): on_shelf to on_loan, in_transit, missing, withdrawn; on_loan to on_shelf, missing; in_transit to on_shelf, missing; missing to on_shelf, withdrawn; withdrawn is final. A copy only moves between states a desk or a van crew can see happen; a withdrawn copy never comes back, because its barcode is reused for new stock.

## Endpoints

| Method | Path | What it does |
|---|---|---|
| POST | `/catalogue/subjects` | add a subject |
| GET | `/catalogue/subjects/{id}` | one subject |
| GET | `/catalogue/subjects` | a page of subjects |
| GET | `/catalogue/subjects/by-parent-id/{id}` | the subjects of one subject |
| DELETE | `/catalogue/subjects/{id}` | delete a subject |
| POST | `/catalogue/works` | add a work |
| GET | `/catalogue/works/{id}` | one work |
| GET | `/catalogue/works` | a page of works |
| GET | `/catalogue/works/by-subject-id/{id}` | the works of one subject |
| DELETE | `/catalogue/works/{id}` | delete a work |
| POST | `/catalogue/series` | add a series |
| GET | `/catalogue/series/{id}` | one series |
| GET | `/catalogue/series` | a page of series |
| DELETE | `/catalogue/series/{id}` | delete a series |
| POST | `/catalogue/editions` | add a edition |
| GET | `/catalogue/editions/{id}` | one edition |
| GET | `/catalogue/editions` | a page of editions |
| GET | `/catalogue/editions/by-work-id/{id}` | the editions of one work |
| GET | `/catalogue/editions/by-series-id/{id}` | the editions of one series |
| DELETE | `/catalogue/editions/{id}` | delete a edition |
| POST | `/catalogue/copies` | add a copy |
| GET | `/catalogue/copies/{id}` | one copy |
| GET | `/catalogue/copies` | a page of copies |
| GET | `/catalogue/copies/by-edition-id/{id}` | the copies of one edition |
| POST | `/catalogue/copies/{id}/status?to=` | move to another status |
