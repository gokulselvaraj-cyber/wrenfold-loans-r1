# Acquisitions

Buys new stock: suppliers, the yearly funds money comes from, purchase orders and their lines, and the suppliers' invoices.

The code is in `loans/acquisitions/`: the records in `models.py`, the rules in `rules.py`, storage in `stores.py`, the operations in `desk.py` (`AcquisitionsDesk`) and the HTTP endpoints in `api.py`, mounted under `/acquisitions`. The tables are in `sql/acquisitions.sql`.

It checks ids against [catalogue](catalogue.md) (`CatalogueDesk`).

## Records

| Record | Table | Fields |
|---|---|---|
| `Supplier` | `acquisitions_suppliers` | name, account_ref, country_code |
| `Fund` | `acquisitions_funds` | code, label, fund_year, allocation_pence |
| `PurchaseOrder` | `acquisitions_purchase_orders` | supplier_id (a `Supplier`), fund_id (a `Fund`), ordered_on, status |
| `OrderLine` | `acquisitions_order_lines` | purchase_order_id (a `PurchaseOrder`), edition_id (a `Edition`), quantity, unit_price_pence |
| `SupplierInvoice` | `acquisitions_supplier_invoices` | purchase_order_id (a `PurchaseOrder`), supplier_ref, invoiced_on, amount_pence |

## Rules

| Rule | Value | What it limits | Why |
|---|---|---|---|
| `MAX_ORDER_LINE_QUANTITY` | 120 | `OrderLine.quantity`, highest value | No title is bought more than 120 at a time; larger quantities go through the reading-group sets process, which has its own supplier terms. |
| `MAX_LINES_PER_ORDER` | 250 | `OrderLine` records sharing one `purchase_order_id` | Suppliers' electronic ordering accepts 250 lines per order; a longer order is split before it is sent. |

## Status changes

`PurchaseOrder.status` (`PURCHASE_ORDER_MOVES`): draft to sent, cancelled; sent to part_received, received, cancelled; part_received to received; received is final; cancelled is final. Once anything on an order has arrived it can no longer be cancelled, because the supplier has a delivery to be paid for.

## Endpoints

| Method | Path | What it does |
|---|---|---|
| POST | `/acquisitions/suppliers` | add a supplier |
| GET | `/acquisitions/suppliers/{id}` | one supplier |
| GET | `/acquisitions/suppliers` | a page of suppliers |
| DELETE | `/acquisitions/suppliers/{id}` | delete a supplier |
| POST | `/acquisitions/funds` | add a fund |
| GET | `/acquisitions/funds/{id}` | one fund |
| GET | `/acquisitions/funds` | a page of funds |
| DELETE | `/acquisitions/funds/{id}` | delete a fund |
| POST | `/acquisitions/purchase-orders` | add a purchase order |
| GET | `/acquisitions/purchase-orders/{id}` | one purchase order |
| GET | `/acquisitions/purchase-orders` | a page of purchase orders |
| GET | `/acquisitions/purchase-orders/by-supplier-id/{id}` | the purchase orders of one supplier |
| GET | `/acquisitions/purchase-orders/by-fund-id/{id}` | the purchase orders of one fund |
| POST | `/acquisitions/purchase-orders/{id}/status?to=` | move to another status |
| POST | `/acquisitions/order-lines` | add a order line |
| GET | `/acquisitions/order-lines/{id}` | one order line |
| GET | `/acquisitions/order-lines` | a page of order lines |
| GET | `/acquisitions/order-lines/by-purchase-order-id/{id}` | the order lines of one purchase order |
| GET | `/acquisitions/order-lines/by-edition-id/{id}` | the order lines of one edition |
| DELETE | `/acquisitions/order-lines/{id}` | delete a order line |
| POST | `/acquisitions/supplier-invoices` | add a supplier invoice |
| GET | `/acquisitions/supplier-invoices/{id}` | one supplier invoice |
| GET | `/acquisitions/supplier-invoices` | a page of supplier invoices |
| GET | `/acquisitions/supplier-invoices/by-purchase-order-id/{id}` | the supplier invoices of one purchase order |
| DELETE | `/acquisitions/supplier-invoices/{id}` | delete a supplier invoice |
