# Wrenfold Loans

Back-end service for the Wrenfold Libraries lending desks: members borrow items, return them and renew them.

## Rules

- A loan lasts 21 days (`LOAN_PERIOD_DAYS`). Twenty-one days keeps popular titles circulating between branches
  while giving members three weekends to finish a book; the circulation board set it in 2023.

## Layout

| Path | What it holds |
|---|---|
| `loans/` | the HTTP API, the loan service and its storage |
| `config/` | runtime settings (values come from the environment) |
| `sql/` | the database schema |
| `scripts/` | deployment helpers |
| `loans/catalogue/` | catalogue (see `docs/domains/catalogue.md`) |
| `loans/membership/` | membership (see `docs/domains/membership.md`) |
| `loans/branches/` | branches (see `docs/domains/branches.md`) |
| `loans/transfers/` | transfers (see `docs/domains/transfers.md`) |
| `loans/acquisitions/` | acquisitions (see `docs/domains/acquisitions.md`) |
| `loans/accounts/` | member accounts (see `docs/domains/accounts.md`) |
| `loans/stocktake/` | stocktake (see `docs/domains/stocktake.md`) |
| `loans/programmes/` | programmes (see `docs/domains/programmes.md`) |
| `loans/digital/` | digital lending (see `docs/domains/digital.md`) |
| `loans/interlending/` | inter-library lending (see `docs/domains/interlending.md`) |
| `loans/volunteers/` | volunteers (see `docs/domains/volunteers.md`) |
| `loans/homeservice/` | home library service (see `docs/domains/homeservice.md`) |
| `loans/localstudies/` | local studies (see `docs/domains/localstudies.md`) |
| `loans/schools/` | schools library service (see `docs/domains/schools.md`) |
| `loans/statistics/` | statistics (see `docs/domains/statistics.md`) |
| `loans/facilities/` | facilities (see `docs/domains/facilities.md`) |
| `loans/publicpc/` | public computers (see `docs/domains/publicpc.md`) |
| `loans/suggestions/` | stock suggestions (see `docs/domains/suggestions.md`) |
| `loans/bookclubs/` | book clubs (see `docs/domains/bookclubs.md`) |
| `loans/shop/` | branch shop (see `docs/domains/shop.md`) |
| `loans/outreach/` | outreach (see `docs/domains/outreach.md`) |
| `loans/rotation/` | stock rotation (see `docs/domains/rotation.md`) |
| `docs/domains/` | one page per back-office package, with the reason for each rule |

## Running

```
pip install -e .
uvicorn loans.app:app --port 8080
```
