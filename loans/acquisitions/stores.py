"""Storage of acquisitions in the branch database (tables in sql/acquisitions.sql)."""
from loans.acquisitions.models import Supplier, Fund, PurchaseOrder, OrderLine, SupplierInvoice
from loans.storage import branch_db


class SupplierStore:
    """Supplier records in table acquisitions_suppliers."""

    def add(self, supplier: Supplier) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO acquisitions_suppliers (id, name, account_ref, country_code) "
                "VALUES (?, ?, ?, ?)",
                supplier.as_row(),
            )

    def get(self, supplier_id: str) -> Supplier | None:
        with branch_db() as db:
            row = db.execute("SELECT id, name, account_ref, country_code FROM acquisitions_suppliers WHERE id = ?", (supplier_id,)).fetchone()
        return Supplier.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[Supplier]:
        with branch_db() as db:
            rows = db.execute("SELECT id, name, account_ref, country_code FROM acquisitions_suppliers ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [Supplier.from_row(r) for r in rows]

    def remove(self, supplier_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM acquisitions_suppliers WHERE id = ?", (supplier_id,))


class FundStore:
    """Fund records in table acquisitions_funds."""

    def add(self, fund: Fund) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO acquisitions_funds (id, code, label, fund_year, allocation_pence) "
                "VALUES (?, ?, ?, ?, ?)",
                fund.as_row(),
            )

    def get(self, fund_id: str) -> Fund | None:
        with branch_db() as db:
            row = db.execute("SELECT id, code, label, fund_year, allocation_pence FROM acquisitions_funds WHERE id = ?", (fund_id,)).fetchone()
        return Fund.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[Fund]:
        with branch_db() as db:
            rows = db.execute("SELECT id, code, label, fund_year, allocation_pence FROM acquisitions_funds ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [Fund.from_row(r) for r in rows]

    def remove(self, fund_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM acquisitions_funds WHERE id = ?", (fund_id,))


class PurchaseOrderStore:
    """PurchaseOrder records in table acquisitions_purchase_orders."""

    def add(self, purchase_order: PurchaseOrder) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO acquisitions_purchase_orders (id, supplier_id, fund_id, ordered_on, status) "
                "VALUES (?, ?, ?, ?, ?)",
                purchase_order.as_row(),
            )

    def get(self, purchase_order_id: str) -> PurchaseOrder | None:
        with branch_db() as db:
            row = db.execute("SELECT id, supplier_id, fund_id, ordered_on, status FROM acquisitions_purchase_orders WHERE id = ?", (purchase_order_id,)).fetchone()
        return PurchaseOrder.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[PurchaseOrder]:
        with branch_db() as db:
            rows = db.execute("SELECT id, supplier_id, fund_id, ordered_on, status FROM acquisitions_purchase_orders ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [PurchaseOrder.from_row(r) for r in rows]

    def by_supplier_id(self, value: str) -> list[PurchaseOrder]:
        with branch_db() as db:
            rows = db.execute("SELECT id, supplier_id, fund_id, ordered_on, status FROM acquisitions_purchase_orders WHERE supplier_id = ? ORDER BY id", (value,)).fetchall()
        return [PurchaseOrder.from_row(r) for r in rows]

    def by_fund_id(self, value: str) -> list[PurchaseOrder]:
        with branch_db() as db:
            rows = db.execute("SELECT id, supplier_id, fund_id, ordered_on, status FROM acquisitions_purchase_orders WHERE fund_id = ? ORDER BY id", (value,)).fetchall()
        return [PurchaseOrder.from_row(r) for r in rows]

    def in_status(self, status: str) -> list[PurchaseOrder]:
        with branch_db() as db:
            rows = db.execute("SELECT id, supplier_id, fund_id, ordered_on, status FROM acquisitions_purchase_orders WHERE status = ? ORDER BY id", (status,)).fetchall()
        return [PurchaseOrder.from_row(r) for r in rows]

    def set_status(self, purchase_order_id: str, status: str) -> None:
        with branch_db() as db:
            db.execute("UPDATE acquisitions_purchase_orders SET status = ? WHERE id = ?", (status, purchase_order_id))


class OrderLineStore:
    """OrderLine records in table acquisitions_order_lines."""

    def add(self, order_line: OrderLine) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO acquisitions_order_lines (id, purchase_order_id, edition_id, quantity, unit_price_pence) "
                "VALUES (?, ?, ?, ?, ?)",
                order_line.as_row(),
            )

    def get(self, order_line_id: str) -> OrderLine | None:
        with branch_db() as db:
            row = db.execute("SELECT id, purchase_order_id, edition_id, quantity, unit_price_pence FROM acquisitions_order_lines WHERE id = ?", (order_line_id,)).fetchone()
        return OrderLine.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[OrderLine]:
        with branch_db() as db:
            rows = db.execute("SELECT id, purchase_order_id, edition_id, quantity, unit_price_pence FROM acquisitions_order_lines ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [OrderLine.from_row(r) for r in rows]

    def by_purchase_order_id(self, value: str) -> list[OrderLine]:
        with branch_db() as db:
            rows = db.execute("SELECT id, purchase_order_id, edition_id, quantity, unit_price_pence FROM acquisitions_order_lines WHERE purchase_order_id = ? ORDER BY id", (value,)).fetchall()
        return [OrderLine.from_row(r) for r in rows]

    def by_edition_id(self, value: str) -> list[OrderLine]:
        with branch_db() as db:
            rows = db.execute("SELECT id, purchase_order_id, edition_id, quantity, unit_price_pence FROM acquisitions_order_lines WHERE edition_id = ? ORDER BY id", (value,)).fetchall()
        return [OrderLine.from_row(r) for r in rows]

    def remove(self, order_line_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM acquisitions_order_lines WHERE id = ?", (order_line_id,))


class SupplierInvoiceStore:
    """SupplierInvoice records in table acquisitions_supplier_invoices."""

    def add(self, supplier_invoice: SupplierInvoice) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO acquisitions_supplier_invoices (id, purchase_order_id, supplier_ref, invoiced_on, amount_pence) "
                "VALUES (?, ?, ?, ?, ?)",
                supplier_invoice.as_row(),
            )

    def get(self, supplier_invoice_id: str) -> SupplierInvoice | None:
        with branch_db() as db:
            row = db.execute("SELECT id, purchase_order_id, supplier_ref, invoiced_on, amount_pence FROM acquisitions_supplier_invoices WHERE id = ?", (supplier_invoice_id,)).fetchone()
        return SupplierInvoice.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[SupplierInvoice]:
        with branch_db() as db:
            rows = db.execute("SELECT id, purchase_order_id, supplier_ref, invoiced_on, amount_pence FROM acquisitions_supplier_invoices ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [SupplierInvoice.from_row(r) for r in rows]

    def by_purchase_order_id(self, value: str) -> list[SupplierInvoice]:
        with branch_db() as db:
            rows = db.execute("SELECT id, purchase_order_id, supplier_ref, invoiced_on, amount_pence FROM acquisitions_supplier_invoices WHERE purchase_order_id = ? ORDER BY id", (value,)).fetchall()
        return [SupplierInvoice.from_row(r) for r in rows]

    def remove(self, supplier_invoice_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM acquisitions_supplier_invoices WHERE id = ?", (supplier_invoice_id,))
