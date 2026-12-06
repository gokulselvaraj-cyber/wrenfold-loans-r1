# Architecture

The lending desk service is a single FastAPI application.

- `loans.api` exposes the checkout, return and member-loan endpoints.
- `loans.service.LoanService` applies the loan rules and calls the repository.
- `loans.repository.LoanRepository` stores loans in the branch database (`sql/schema.sql`).
- `loans.terms.compute_due_date` works out the due date, moving it off Sundays.

Members, titles, items and loans are separate tables; each row carries the ids of the rows it refers to.

## Back-office packages

Alongside the loan endpoints, `loans/app.py` mounts one router per back-office package. Each package keeps its records in its own tables (`sql/<package>.sql`) through `loans.storage.branch_db`, and checks ids that belong to another package through that package's desk class.

- `loans.catalogue` (catalogue), mounted under `/catalogue`.
- `loans.membership` (membership), mounted under `/membership`.
- `loans.branches` (branches), mounted under `/branches`.
- `loans.transfers` (transfers), mounted under `/transfers`; uses `CatalogueDesk`, `BranchesDesk`.
- `loans.acquisitions` (acquisitions), mounted under `/acquisitions`; uses `CatalogueDesk`.
- `loans.accounts` (member accounts), mounted under `/accounts`.
- `loans.stocktake` (stocktake), mounted under `/stocktake`; uses `BranchesDesk`, `CatalogueDesk`.
- `loans.programmes` (programmes), mounted under `/programmes`; uses `BranchesDesk`.
- `loans.digital` (digital lending), mounted under `/digital`; uses `CatalogueDesk`, `AcquisitionsDesk`.
- `loans.interlending` (inter-library lending), mounted under `/interlending`; uses `CatalogueDesk`.
- `loans.volunteers` (volunteers), mounted under `/volunteers`; uses `BranchesDesk`.
- `loans.homeservice` (home library service), mounted under `/homeservice`; uses `CatalogueDesk`.
- `loans.localstudies` (local studies), mounted under `/localstudies`.
- `loans.schools` (schools library service), mounted under `/schools`; uses `CatalogueDesk`.
- `loans.statistics` (statistics), mounted under `/statistics`; uses `BranchesDesk`.
- `loans.facilities` (facilities), mounted under `/facilities`; uses `BranchesDesk`.
- `loans.publicpc` (public computers), mounted under `/publicpc`; uses `BranchesDesk`.
- `loans.suggestions` (stock suggestions), mounted under `/suggestions`.
- `loans.bookclubs` (book clubs), mounted under `/bookclubs`; uses `BranchesDesk`, `CatalogueDesk`.
- `loans.shop` (branch shop), mounted under `/shop`; uses `BranchesDesk`.
- `loans.outreach` (outreach), mounted under `/outreach`.
- `loans.rotation` (stock rotation), mounted under `/rotation`; uses `BranchesDesk`, `CatalogueDesk`.

Each package is described in `docs/domains/`.
