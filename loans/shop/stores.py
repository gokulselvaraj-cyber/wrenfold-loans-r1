"""Storage of branch shop in the branch database (tables in sql/shop.sql)."""
from loans.shop.models import Till, TillSession, SaleItem, Sale, SaleLine
from loans.storage import branch_db


class TillStore:
    """Till records in table shop_tills."""

    def add(self, till: Till) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO shop_tills (id, branch_id, label) "
                "VALUES (?, ?, ?)",
                till.as_row(),
            )

    def get(self, till_id: str) -> Till | None:
        with branch_db() as db:
            row = db.execute("SELECT id, branch_id, label FROM shop_tills WHERE id = ?", (till_id,)).fetchone()
        return Till.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[Till]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, label FROM shop_tills ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [Till.from_row(r) for r in rows]

    def by_branch_id(self, value: str) -> list[Till]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, label FROM shop_tills WHERE branch_id = ? ORDER BY id", (value,)).fetchall()
        return [Till.from_row(r) for r in rows]

    def remove(self, till_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM shop_tills WHERE id = ?", (till_id,))


class TillSessionStore:
    """TillSession records in table shop_till_sessions."""

    def add(self, till_session: TillSession) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO shop_till_sessions (id, till_id, opened_on, opening_float_pence, status) "
                "VALUES (?, ?, ?, ?, ?)",
                till_session.as_row(),
            )

    def get(self, till_session_id: str) -> TillSession | None:
        with branch_db() as db:
            row = db.execute("SELECT id, till_id, opened_on, opening_float_pence, status FROM shop_till_sessions WHERE id = ?", (till_session_id,)).fetchone()
        return TillSession.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[TillSession]:
        with branch_db() as db:
            rows = db.execute("SELECT id, till_id, opened_on, opening_float_pence, status FROM shop_till_sessions ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [TillSession.from_row(r) for r in rows]

    def by_till_id(self, value: str) -> list[TillSession]:
        with branch_db() as db:
            rows = db.execute("SELECT id, till_id, opened_on, opening_float_pence, status FROM shop_till_sessions WHERE till_id = ? ORDER BY id", (value,)).fetchall()
        return [TillSession.from_row(r) for r in rows]

    def in_status(self, status: str) -> list[TillSession]:
        with branch_db() as db:
            rows = db.execute("SELECT id, till_id, opened_on, opening_float_pence, status FROM shop_till_sessions WHERE status = ? ORDER BY id", (status,)).fetchall()
        return [TillSession.from_row(r) for r in rows]

    def set_status(self, till_session_id: str, status: str) -> None:
        with branch_db() as db:
            db.execute("UPDATE shop_till_sessions SET status = ? WHERE id = ?", (status, till_session_id))


class SaleItemStore:
    """SaleItem records in table shop_sale_items."""

    def add(self, sale_item: SaleItem) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO shop_sale_items (id, code, label, price_pence, vat_band_code) "
                "VALUES (?, ?, ?, ?, ?)",
                sale_item.as_row(),
            )

    def get(self, sale_item_id: str) -> SaleItem | None:
        with branch_db() as db:
            row = db.execute("SELECT id, code, label, price_pence, vat_band_code FROM shop_sale_items WHERE id = ?", (sale_item_id,)).fetchone()
        return SaleItem.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[SaleItem]:
        with branch_db() as db:
            rows = db.execute("SELECT id, code, label, price_pence, vat_band_code FROM shop_sale_items ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [SaleItem.from_row(r) for r in rows]

    def remove(self, sale_item_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM shop_sale_items WHERE id = ?", (sale_item_id,))


class SaleStore:
    """Sale records in table shop_sales."""

    def add(self, sale: Sale) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO shop_sales (id, till_session_id, sold_on, total_pence) "
                "VALUES (?, ?, ?, ?)",
                sale.as_row(),
            )

    def get(self, sale_id: str) -> Sale | None:
        with branch_db() as db:
            row = db.execute("SELECT id, till_session_id, sold_on, total_pence FROM shop_sales WHERE id = ?", (sale_id,)).fetchone()
        return Sale.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[Sale]:
        with branch_db() as db:
            rows = db.execute("SELECT id, till_session_id, sold_on, total_pence FROM shop_sales ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [Sale.from_row(r) for r in rows]

    def by_till_session_id(self, value: str) -> list[Sale]:
        with branch_db() as db:
            rows = db.execute("SELECT id, till_session_id, sold_on, total_pence FROM shop_sales WHERE till_session_id = ? ORDER BY id", (value,)).fetchall()
        return [Sale.from_row(r) for r in rows]

    def remove(self, sale_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM shop_sales WHERE id = ?", (sale_id,))


class SaleLineStore:
    """SaleLine records in table shop_sale_lines."""

    def add(self, sale_line: SaleLine) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO shop_sale_lines (id, sale_id, sale_item_id, quantity) "
                "VALUES (?, ?, ?, ?)",
                sale_line.as_row(),
            )

    def get(self, sale_line_id: str) -> SaleLine | None:
        with branch_db() as db:
            row = db.execute("SELECT id, sale_id, sale_item_id, quantity FROM shop_sale_lines WHERE id = ?", (sale_line_id,)).fetchone()
        return SaleLine.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[SaleLine]:
        with branch_db() as db:
            rows = db.execute("SELECT id, sale_id, sale_item_id, quantity FROM shop_sale_lines ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [SaleLine.from_row(r) for r in rows]

    def by_sale_id(self, value: str) -> list[SaleLine]:
        with branch_db() as db:
            rows = db.execute("SELECT id, sale_id, sale_item_id, quantity FROM shop_sale_lines WHERE sale_id = ? ORDER BY id", (value,)).fetchall()
        return [SaleLine.from_row(r) for r in rows]

    def by_sale_item_id(self, value: str) -> list[SaleLine]:
        with branch_db() as db:
            rows = db.execute("SELECT id, sale_id, sale_item_id, quantity FROM shop_sale_lines WHERE sale_item_id = ? ORDER BY id", (value,)).fetchall()
        return [SaleLine.from_row(r) for r in rows]

    def remove(self, sale_line_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM shop_sale_lines WHERE id = ?", (sale_line_id,))
