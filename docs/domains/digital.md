# Digital lending

Lends e-books and e-audio: the licences bought for each edition, the loans made under them, the devices members read on, the waiting lists and the monthly usage the supplier is paid on.

The code is in `loans/digital/`: the records in `models.py`, the rules in `rules.py`, storage in `stores.py`, the operations in `desk.py` (`DigitalDesk`) and the HTTP endpoints in `api.py`, mounted under `/digital`. The tables are in `sql/digital.sql`.

It checks ids against [catalogue](catalogue.md) (`CatalogueDesk`), [acquisitions](acquisitions.md) (`AcquisitionsDesk`).

## Records

| Record | Table | Fields |
|---|---|---|
| `DigitalLicence` | `digital_digital_licences` | edition_id (a `Edition`), supplier_id (a `Supplier`), model_code, concurrent_readers, expires_on |
| `DigitalLending` | `digital_digital_lendings` | digital_licence_id (a `DigitalLicence`), member_id, started_on, ends_on |
| `ReaderDevice` | `digital_reader_devices` | member_id, platform_code, registered_on |
| `LicenceWaitlist` | `digital_licence_waitlists` | digital_licence_id (a `DigitalLicence`), member_id, joined_on |
| `LicenceUsage` | `digital_licence_usage` | digital_licence_id (a `DigitalLicence`), usage_month, lendings_counted |

## Rules

| Rule | Value | What it limits | Why |
|---|---|---|---|
| `MAX_DIGITAL_LENDING_DAYS` | 21 | days from `DigitalLending.started_on` to `ends_on` | Digital loans match the three-week print loan so that members see one rule for both. |
| `MAX_DEVICES_PER_MEMBER` | 6 | `ReaderDevice` records sharing one `member_id` | The supplier's terms allow six registered devices per reader account. |
| `MAX_WAITLIST_PER_LICENCE` | 200 | `LicenceWaitlist` records sharing one `digital_licence_id` | Beyond two hundred people waiting, the stock team buys another licence instead of growing the list, so the list is closed at that size. |

## Endpoints

| Method | Path | What it does |
|---|---|---|
| POST | `/digital/digital-licences` | add a digital licence |
| GET | `/digital/digital-licences/{id}` | one digital licence |
| GET | `/digital/digital-licences` | a page of digital licences |
| GET | `/digital/digital-licences/by-edition-id/{id}` | the digital licences of one edition |
| GET | `/digital/digital-licences/by-supplier-id/{id}` | the digital licences of one supplier |
| DELETE | `/digital/digital-licences/{id}` | delete a digital licence |
| POST | `/digital/digital-lendings` | add a digital lending |
| GET | `/digital/digital-lendings/{id}` | one digital lending |
| GET | `/digital/digital-lendings` | a page of digital lendings |
| GET | `/digital/digital-lendings/by-digital-licence-id/{id}` | the digital lendings of one digital licence |
| DELETE | `/digital/digital-lendings/{id}` | delete a digital lending |
| POST | `/digital/reader-devices` | add a reader device |
| GET | `/digital/reader-devices/{id}` | one reader device |
| GET | `/digital/reader-devices` | a page of reader devices |
| DELETE | `/digital/reader-devices/{id}` | delete a reader device |
| POST | `/digital/licence-waitlists` | add a licence waitlist |
| GET | `/digital/licence-waitlists/{id}` | one licence waitlist |
| GET | `/digital/licence-waitlists` | a page of licence waitlists |
| GET | `/digital/licence-waitlists/by-digital-licence-id/{id}` | the licence waitlists of one digital licence |
| DELETE | `/digital/licence-waitlists/{id}` | delete a licence waitlist |
| POST | `/digital/licence-usage` | add a licence usage |
| GET | `/digital/licence-usage/{id}` | one licence usage |
| GET | `/digital/licence-usage` | a page of licence usage |
| GET | `/digital/licence-usage/by-digital-licence-id/{id}` | the licence usage of one digital licence |
| DELETE | `/digital/licence-usage/{id}` | delete a licence usage |
