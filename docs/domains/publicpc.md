# Public computers

Runs the public computers and printing: the machines, bookings, print jobs, print price bands and members' free print allowances.

The code is in `loans/publicpc/`: the records in `models.py`, the rules in `rules.py`, storage in `stores.py`, the operations in `desk.py` (`PublicpcDesk`) and the HTTP endpoints in `api.py`, mounted under `/publicpc`. The tables are in `sql/publicpc.sql`.

It checks ids against [branches](branches.md) (`BranchesDesk`).

## Records

| Record | Table | Fields |
|---|---|---|
| `PublicComputer` | `publicpc_public_computers` | branch_id (a `Branch`), asset_tag, accessible |
| `ComputerBooking` | `publicpc_computer_bookings` | public_computer_id (a `PublicComputer`), member_id, booked_for, starts_at, minutes |
| `PrintPriceBand` | `publicpc_print_price_bands` | code, label, pence_per_page |
| `PrintJob` | `publicpc_print_jobs` | public_computer_id (a `PublicComputer`), print_price_band_id (a `PrintPriceBand`), pages, printed_on |
| `PrintAllowance` | `publicpc_print_allowances` | member_id, allowance_month, free_pages |

## Rules

| Rule | Value | What it limits | Why |
|---|---|---|---|
| `MAX_BOOKING_MINUTES` | 120 | `ComputerBooking.minutes`, highest value | Two hours per booking keeps machines free for others at busy times; longer sessions are booked again at the desk. |
| `MAX_PAGES_PER_PRINT_JOB` | 200 | `PrintJob.pages`, highest value | Printers jam on runs longer than about two hundred pages; longer jobs are split. |

## Endpoints

| Method | Path | What it does |
|---|---|---|
| POST | `/publicpc/public-computers` | add a public computer |
| GET | `/publicpc/public-computers/{id}` | one public computer |
| GET | `/publicpc/public-computers` | a page of public computers |
| GET | `/publicpc/public-computers/by-branch-id/{id}` | the public computers of one branch |
| DELETE | `/publicpc/public-computers/{id}` | delete a public computer |
| POST | `/publicpc/computer-bookings` | add a computer booking |
| GET | `/publicpc/computer-bookings/{id}` | one computer booking |
| GET | `/publicpc/computer-bookings` | a page of computer bookings |
| GET | `/publicpc/computer-bookings/by-public-computer-id/{id}` | the computer bookings of one public computer |
| DELETE | `/publicpc/computer-bookings/{id}` | delete a computer booking |
| POST | `/publicpc/print-price-bands` | add a print price band |
| GET | `/publicpc/print-price-bands/{id}` | one print price band |
| GET | `/publicpc/print-price-bands` | a page of print price bands |
| DELETE | `/publicpc/print-price-bands/{id}` | delete a print price band |
| POST | `/publicpc/print-jobs` | add a print job |
| GET | `/publicpc/print-jobs/{id}` | one print job |
| GET | `/publicpc/print-jobs` | a page of print jobs |
| GET | `/publicpc/print-jobs/by-public-computer-id/{id}` | the print jobs of one public computer |
| GET | `/publicpc/print-jobs/by-print-price-band-id/{id}` | the print jobs of one print price band |
| DELETE | `/publicpc/print-jobs/{id}` | delete a print job |
| POST | `/publicpc/print-allowances` | add a print allowance |
| GET | `/publicpc/print-allowances/{id}` | one print allowance |
| GET | `/publicpc/print-allowances` | a page of print allowances |
| DELETE | `/publicpc/print-allowances/{id}` | delete a print allowance |
