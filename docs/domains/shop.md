# Branch shop

Sells small items at the counter: the tills, each till session, the items for sale, the sales and their lines.

The code is in `loans/shop/`: the records in `models.py`, the rules in `rules.py`, storage in `stores.py`, the operations in `desk.py` (`ShopDesk`) and the HTTP endpoints in `api.py`, mounted under `/shop`. The tables are in `sql/shop.sql`.

It checks ids against [branches](branches.md) (`BranchesDesk`).

## Records

| Record | Table | Fields |
|---|---|---|
| `Till` | `shop_tills` | branch_id (a `Branch`), label |
| `TillSession` | `shop_till_sessions` | till_id (a `Till`), opened_on, opening_float_pence, status |
| `SaleItem` | `shop_sale_items` | code, label, price_pence, vat_band_code |
| `Sale` | `shop_sales` | till_session_id (a `TillSession`), sold_on, total_pence |
| `SaleLine` | `shop_sale_lines` | sale_id (a `Sale`), sale_item_id (a `SaleItem`), quantity |

## Rules

| Rule | Value | What it limits | Why |
|---|---|---|---|
| `MAX_OPENING_FLOAT_PENCE` | 5,000 | `TillSession.opening_float_pence`, highest value | The council's cash-handling policy allows at most £50 in a branch till at opening. |
| `MAX_LINES_PER_SALE` | 30 | `SaleLine` records sharing one `sale_id` | The counter receipt printer fits thirty lines; a longer sale is rung up as two. |

## Status changes

`TillSession.status` (`TILL_SESSION_MOVES`): open to closed; closed to banked; banked is final. A session is closed and counted before its takings are banked, so each banking slip matches one counted session.

## Endpoints

| Method | Path | What it does |
|---|---|---|
| POST | `/shop/tills` | add a till |
| GET | `/shop/tills/{id}` | one till |
| GET | `/shop/tills` | a page of tills |
| GET | `/shop/tills/by-branch-id/{id}` | the tills of one branch |
| DELETE | `/shop/tills/{id}` | delete a till |
| POST | `/shop/till-sessions` | add a till session |
| GET | `/shop/till-sessions/{id}` | one till session |
| GET | `/shop/till-sessions` | a page of till sessions |
| GET | `/shop/till-sessions/by-till-id/{id}` | the till sessions of one till |
| POST | `/shop/till-sessions/{id}/status?to=` | move to another status |
| POST | `/shop/sale-items` | add a sale item |
| GET | `/shop/sale-items/{id}` | one sale item |
| GET | `/shop/sale-items` | a page of sale items |
| DELETE | `/shop/sale-items/{id}` | delete a sale item |
| POST | `/shop/sales` | add a sale |
| GET | `/shop/sales/{id}` | one sale |
| GET | `/shop/sales` | a page of sales |
| GET | `/shop/sales/by-till-session-id/{id}` | the sales of one till session |
| DELETE | `/shop/sales/{id}` | delete a sale |
| POST | `/shop/sale-lines` | add a sale line |
| GET | `/shop/sale-lines/{id}` | one sale line |
| GET | `/shop/sale-lines` | a page of sale lines |
| GET | `/shop/sale-lines/by-sale-id/{id}` | the sale lines of one sale |
| GET | `/shop/sale-lines/by-sale-item-id/{id}` | the sale lines of one sale item |
| DELETE | `/shop/sale-lines/{id}` | delete a sale line |
