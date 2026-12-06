# Inter-library lending

Borrows from and lends to partner libraries: the partners, requests for items, the parcels sent out and back, and the partners' invoices.

The code is in `loans/interlending/`: the records in `models.py`, the rules in `rules.py`, storage in `stores.py`, the operations in `desk.py` (`InterlendingDesk`) and the HTTP endpoints in `api.py`, mounted under `/interlending`. The tables are in `sql/interlending.sql`.

It checks ids against [catalogue](catalogue.md) (`CatalogueDesk`).

## Records

| Record | Table | Fields |
|---|---|---|
| `PartnerLibrary` | `interlending_partner_libraries` | code, name, network_code |
| `LendingRequest` | `interlending_lending_requests` | partner_library_id (a `PartnerLibrary`), edition_id (a `Edition`), member_id, requested_on, status |
| `OutboundParcel` | `interlending_outbound_parcels` | lending_request_id (a `LendingRequest`), sent_on, carrier_code, carrier_ref |
| `InboundParcel` | `interlending_inbound_parcels` | lending_request_id (a `LendingRequest`), received_on, carrier_code |
| `PartnerInvoice` | `interlending_partner_invoices` | partner_library_id (a `PartnerLibrary`), invoice_ref, invoiced_on, amount_pence |

## Rules

| Rule | Value | What it limits | Why |
|---|---|---|---|
| `PARTNER_REPLY_DAYS` | 21 | days after `LendingRequest.requested_on` before a requested record becomes lapsed | The regional network's agreement gives a partner three weeks to answer a request. |

## Status changes

`LendingRequest.status` (`LENDING_REQUEST_MOVES`): requested to accepted, declined, lapsed; accepted to returned; declined is final; lapsed is final; returned is final. Partners answer once; a declined or lapsed request is sent to another partner as a new request.

## Endpoints

| Method | Path | What it does |
|---|---|---|
| POST | `/interlending/partner-libraries` | add a partner library |
| GET | `/interlending/partner-libraries/{id}` | one partner library |
| GET | `/interlending/partner-libraries` | a page of partner libraries |
| DELETE | `/interlending/partner-libraries/{id}` | delete a partner library |
| POST | `/interlending/lending-requests` | add a lending request |
| GET | `/interlending/lending-requests/{id}` | one lending request |
| GET | `/interlending/lending-requests` | a page of lending requests |
| GET | `/interlending/lending-requests/by-partner-library-id/{id}` | the lending requests of one partner library |
| GET | `/interlending/lending-requests/by-edition-id/{id}` | the lending requests of one edition |
| POST | `/interlending/lending-requests/{id}/status?to=` | move to another status |
| POST | `/interlending/outbound-parcels` | add a outbound parcel |
| GET | `/interlending/outbound-parcels/{id}` | one outbound parcel |
| GET | `/interlending/outbound-parcels` | a page of outbound parcels |
| GET | `/interlending/outbound-parcels/by-lending-request-id/{id}` | the outbound parcels of one lending request |
| DELETE | `/interlending/outbound-parcels/{id}` | delete a outbound parcel |
| POST | `/interlending/inbound-parcels` | add a inbound parcel |
| GET | `/interlending/inbound-parcels/{id}` | one inbound parcel |
| GET | `/interlending/inbound-parcels` | a page of inbound parcels |
| GET | `/interlending/inbound-parcels/by-lending-request-id/{id}` | the inbound parcels of one lending request |
| DELETE | `/interlending/inbound-parcels/{id}` | delete a inbound parcel |
| POST | `/interlending/partner-invoices` | add a partner invoice |
| GET | `/interlending/partner-invoices/{id}` | one partner invoice |
| GET | `/interlending/partner-invoices` | a page of partner invoices |
| GET | `/interlending/partner-invoices/by-partner-library-id/{id}` | the partner invoices of one partner library |
| DELETE | `/interlending/partner-invoices/{id}` | delete a partner invoice |

## Nightly job

`lapse_unanswered_partner_requests` in `loans/interlending/jobs.py` runs at 02:20 every night. It moves each requested `LendingRequest` whose `requested_on` is more than `PARTNER_REPLY_DAYS` (21) days old to lapsed, through `InterlendingDesk.lapse_lending_requests`.
