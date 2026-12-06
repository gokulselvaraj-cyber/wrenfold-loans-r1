# Schools library service

Serves the schools that subscribe: their accounts, the topic boxes lent to classes, what is in each box, visits to schools and the exchange rounds when boxes are swapped.

The code is in `loans/schools/`: the records in `models.py`, the rules in `rules.py`, storage in `stores.py`, the operations in `desk.py` (`SchoolsDesk`) and the HTTP endpoints in `api.py`, mounted under `/schools`. The tables are in `sql/schools.sql`.

It checks ids against [catalogue](catalogue.md) (`CatalogueDesk`).

## Records

| Record | Table | Fields |
|---|---|---|
| `SchoolAccount` | `schools_school_accounts` | school_code, name, pupils, subscribed_until |
| `ExchangeRound` | `schools_exchange_rounds` | term_code, starts_on, ends_on |
| `TopicBox` | `schools_topic_boxes` | school_account_id (a `SchoolAccount`), exchange_round_id (a `ExchangeRound`), topic_code, status |
| `TopicBoxItem` | `schools_topic_box_items` | topic_box_id (a `TopicBox`), copy_id (a `Copy`) |
| `SchoolVisit` | `schools_school_visits` | school_account_id (a `SchoolAccount`), visit_date, classes_seen |

## Rules

| Rule | Value | What it limits | Why |
|---|---|---|---|
| `MAX_ITEMS_PER_TOPIC_BOX` | 35 | `TopicBoxItem` records sharing one `topic_box_id` | Thirty-five items fill a topic box and match one class of thirty plus a few for the teacher. |
| `MAX_EXCHANGE_ROUND_DAYS` | 100 | days from `ExchangeRound.starts_on` to `ends_on` | An exchange round lasts at most one school term. |

## Status changes

`TopicBox.status` (`TOPIC_BOX_MOVES`): packing to with_school; with_school to back; back is final. A box goes out once per exchange round and comes back once; the next round packs a new box.

## Endpoints

| Method | Path | What it does |
|---|---|---|
| POST | `/schools/school-accounts` | add a school account |
| GET | `/schools/school-accounts/{id}` | one school account |
| GET | `/schools/school-accounts` | a page of school accounts |
| DELETE | `/schools/school-accounts/{id}` | delete a school account |
| POST | `/schools/exchange-rounds` | add a exchange round |
| GET | `/schools/exchange-rounds/{id}` | one exchange round |
| GET | `/schools/exchange-rounds` | a page of exchange rounds |
| DELETE | `/schools/exchange-rounds/{id}` | delete a exchange round |
| POST | `/schools/topic-boxes` | add a topic box |
| GET | `/schools/topic-boxes/{id}` | one topic box |
| GET | `/schools/topic-boxes` | a page of topic boxes |
| GET | `/schools/topic-boxes/by-school-account-id/{id}` | the topic boxes of one school account |
| GET | `/schools/topic-boxes/by-exchange-round-id/{id}` | the topic boxes of one exchange round |
| POST | `/schools/topic-boxes/{id}/status?to=` | move to another status |
| POST | `/schools/topic-box-items` | add a topic box item |
| GET | `/schools/topic-box-items/{id}` | one topic box item |
| GET | `/schools/topic-box-items` | a page of topic box items |
| GET | `/schools/topic-box-items/by-topic-box-id/{id}` | the topic box items of one topic box |
| GET | `/schools/topic-box-items/by-copy-id/{id}` | the topic box items of one copy |
| DELETE | `/schools/topic-box-items/{id}` | delete a topic box item |
| POST | `/schools/school-visits` | add a school visit |
| GET | `/schools/school-visits/{id}` | one school visit |
| GET | `/schools/school-visits` | a page of school visits |
| GET | `/schools/school-visits/by-school-account-id/{id}` | the school visits of one school account |
| DELETE | `/schools/school-visits/{id}` | delete a school visit |
