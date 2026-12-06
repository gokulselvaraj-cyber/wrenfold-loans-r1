"""Storage of stocktake in the branch database (tables in sql/stocktake.sql)."""
from loans.stocktake.models import ShelfCount, ShelfCountLine, CountDiscrepancy, CopyWithdrawal, CopyRepair
from loans.storage import branch_db


class ShelfCountStore:
    """ShelfCount records in table stocktake_shelf_counts."""

    def add(self, shelf_count: ShelfCount) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO stocktake_shelf_counts (id, branch_id, started_on, status, finished_on) "
                "VALUES (?, ?, ?, ?, ?)",
                shelf_count.as_row(),
            )

    def get(self, shelf_count_id: str) -> ShelfCount | None:
        with branch_db() as db:
            row = db.execute("SELECT id, branch_id, started_on, status, finished_on FROM stocktake_shelf_counts WHERE id = ?", (shelf_count_id,)).fetchone()
        return ShelfCount.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[ShelfCount]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, started_on, status, finished_on FROM stocktake_shelf_counts ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [ShelfCount.from_row(r) for r in rows]

    def by_branch_id(self, value: str) -> list[ShelfCount]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, started_on, status, finished_on FROM stocktake_shelf_counts WHERE branch_id = ? ORDER BY id", (value,)).fetchall()
        return [ShelfCount.from_row(r) for r in rows]

    def in_status(self, status: str) -> list[ShelfCount]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, started_on, status, finished_on FROM stocktake_shelf_counts WHERE status = ? ORDER BY id", (status,)).fetchall()
        return [ShelfCount.from_row(r) for r in rows]

    def set_status(self, shelf_count_id: str, status: str) -> None:
        with branch_db() as db:
            db.execute("UPDATE stocktake_shelf_counts SET status = ? WHERE id = ?", (status, shelf_count_id))


class ShelfCountLineStore:
    """ShelfCountLine records in table stocktake_shelf_count_lines."""

    def add(self, shelf_count_line: ShelfCountLine) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO stocktake_shelf_count_lines (id, shelf_count_id, shelf_mark, copies_scanned) "
                "VALUES (?, ?, ?, ?)",
                shelf_count_line.as_row(),
            )

    def get(self, shelf_count_line_id: str) -> ShelfCountLine | None:
        with branch_db() as db:
            row = db.execute("SELECT id, shelf_count_id, shelf_mark, copies_scanned FROM stocktake_shelf_count_lines WHERE id = ?", (shelf_count_line_id,)).fetchone()
        return ShelfCountLine.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[ShelfCountLine]:
        with branch_db() as db:
            rows = db.execute("SELECT id, shelf_count_id, shelf_mark, copies_scanned FROM stocktake_shelf_count_lines ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [ShelfCountLine.from_row(r) for r in rows]

    def by_shelf_count_id(self, value: str) -> list[ShelfCountLine]:
        with branch_db() as db:
            rows = db.execute("SELECT id, shelf_count_id, shelf_mark, copies_scanned FROM stocktake_shelf_count_lines WHERE shelf_count_id = ? ORDER BY id", (value,)).fetchall()
        return [ShelfCountLine.from_row(r) for r in rows]

    def remove(self, shelf_count_line_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM stocktake_shelf_count_lines WHERE id = ?", (shelf_count_line_id,))


class CountDiscrepancyStore:
    """CountDiscrepancy records in table stocktake_count_discrepancies."""

    def add(self, count_discrepancy: CountDiscrepancy) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO stocktake_count_discrepancies (id, shelf_count_id, copy_id, kind_code) "
                "VALUES (?, ?, ?, ?)",
                count_discrepancy.as_row(),
            )

    def get(self, count_discrepancy_id: str) -> CountDiscrepancy | None:
        with branch_db() as db:
            row = db.execute("SELECT id, shelf_count_id, copy_id, kind_code FROM stocktake_count_discrepancies WHERE id = ?", (count_discrepancy_id,)).fetchone()
        return CountDiscrepancy.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[CountDiscrepancy]:
        with branch_db() as db:
            rows = db.execute("SELECT id, shelf_count_id, copy_id, kind_code FROM stocktake_count_discrepancies ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [CountDiscrepancy.from_row(r) for r in rows]

    def by_shelf_count_id(self, value: str) -> list[CountDiscrepancy]:
        with branch_db() as db:
            rows = db.execute("SELECT id, shelf_count_id, copy_id, kind_code FROM stocktake_count_discrepancies WHERE shelf_count_id = ? ORDER BY id", (value,)).fetchall()
        return [CountDiscrepancy.from_row(r) for r in rows]

    def by_copy_id(self, value: str) -> list[CountDiscrepancy]:
        with branch_db() as db:
            rows = db.execute("SELECT id, shelf_count_id, copy_id, kind_code FROM stocktake_count_discrepancies WHERE copy_id = ? ORDER BY id", (value,)).fetchall()
        return [CountDiscrepancy.from_row(r) for r in rows]

    def remove(self, count_discrepancy_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM stocktake_count_discrepancies WHERE id = ?", (count_discrepancy_id,))


class CopyWithdrawalStore:
    """CopyWithdrawal records in table stocktake_copy_withdrawals."""

    def add(self, copy_withdrawal: CopyWithdrawal) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO stocktake_copy_withdrawals (id, copy_id, withdrawn_on, reason_code) "
                "VALUES (?, ?, ?, ?)",
                copy_withdrawal.as_row(),
            )

    def get(self, copy_withdrawal_id: str) -> CopyWithdrawal | None:
        with branch_db() as db:
            row = db.execute("SELECT id, copy_id, withdrawn_on, reason_code FROM stocktake_copy_withdrawals WHERE id = ?", (copy_withdrawal_id,)).fetchone()
        return CopyWithdrawal.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[CopyWithdrawal]:
        with branch_db() as db:
            rows = db.execute("SELECT id, copy_id, withdrawn_on, reason_code FROM stocktake_copy_withdrawals ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [CopyWithdrawal.from_row(r) for r in rows]

    def by_copy_id(self, value: str) -> list[CopyWithdrawal]:
        with branch_db() as db:
            rows = db.execute("SELECT id, copy_id, withdrawn_on, reason_code FROM stocktake_copy_withdrawals WHERE copy_id = ? ORDER BY id", (value,)).fetchall()
        return [CopyWithdrawal.from_row(r) for r in rows]

    def remove(self, copy_withdrawal_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM stocktake_copy_withdrawals WHERE id = ?", (copy_withdrawal_id,))


class CopyRepairStore:
    """CopyRepair records in table stocktake_copy_repairs."""

    def add(self, copy_repair: CopyRepair) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO stocktake_copy_repairs (id, copy_id, sent_on, binder_ref, returned_on) "
                "VALUES (?, ?, ?, ?, ?)",
                copy_repair.as_row(),
            )

    def get(self, copy_repair_id: str) -> CopyRepair | None:
        with branch_db() as db:
            row = db.execute("SELECT id, copy_id, sent_on, binder_ref, returned_on FROM stocktake_copy_repairs WHERE id = ?", (copy_repair_id,)).fetchone()
        return CopyRepair.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[CopyRepair]:
        with branch_db() as db:
            rows = db.execute("SELECT id, copy_id, sent_on, binder_ref, returned_on FROM stocktake_copy_repairs ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [CopyRepair.from_row(r) for r in rows]

    def by_copy_id(self, value: str) -> list[CopyRepair]:
        with branch_db() as db:
            rows = db.execute("SELECT id, copy_id, sent_on, binder_ref, returned_on FROM stocktake_copy_repairs WHERE copy_id = ? ORDER BY id", (value,)).fetchall()
        return [CopyRepair.from_row(r) for r in rows]

    def remove(self, copy_repair_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM stocktake_copy_repairs WHERE id = ?", (copy_repair_id,))
