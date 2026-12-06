"""Storage of transfers in the branch database (tables in sql/transfers.sql)."""
from loans.transfers.models import VanRun, TransferRequest, Crate, CrateLine, CrateReceipt
from loans.storage import branch_db


class VanRunStore:
    """VanRun records in table transfers_van_runs."""

    def add(self, van_run: VanRun) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO transfers_van_runs (id, route_code, run_date, departs_at) "
                "VALUES (?, ?, ?, ?)",
                van_run.as_row(),
            )

    def get(self, van_run_id: str) -> VanRun | None:
        with branch_db() as db:
            row = db.execute("SELECT id, route_code, run_date, departs_at FROM transfers_van_runs WHERE id = ?", (van_run_id,)).fetchone()
        return VanRun.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[VanRun]:
        with branch_db() as db:
            rows = db.execute("SELECT id, route_code, run_date, departs_at FROM transfers_van_runs ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [VanRun.from_row(r) for r in rows]

    def remove(self, van_run_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM transfers_van_runs WHERE id = ?", (van_run_id,))


class TransferRequestStore:
    """TransferRequest records in table transfers_transfer_requests."""

    def add(self, transfer_request: TransferRequest) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO transfers_transfer_requests (id, copy_id, from_branch_id, to_branch_id, requested_on, status) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                transfer_request.as_row(),
            )

    def get(self, transfer_request_id: str) -> TransferRequest | None:
        with branch_db() as db:
            row = db.execute("SELECT id, copy_id, from_branch_id, to_branch_id, requested_on, status FROM transfers_transfer_requests WHERE id = ?", (transfer_request_id,)).fetchone()
        return TransferRequest.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[TransferRequest]:
        with branch_db() as db:
            rows = db.execute("SELECT id, copy_id, from_branch_id, to_branch_id, requested_on, status FROM transfers_transfer_requests ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [TransferRequest.from_row(r) for r in rows]

    def by_copy_id(self, value: str) -> list[TransferRequest]:
        with branch_db() as db:
            rows = db.execute("SELECT id, copy_id, from_branch_id, to_branch_id, requested_on, status FROM transfers_transfer_requests WHERE copy_id = ? ORDER BY id", (value,)).fetchall()
        return [TransferRequest.from_row(r) for r in rows]

    def by_from_branch_id(self, value: str) -> list[TransferRequest]:
        with branch_db() as db:
            rows = db.execute("SELECT id, copy_id, from_branch_id, to_branch_id, requested_on, status FROM transfers_transfer_requests WHERE from_branch_id = ? ORDER BY id", (value,)).fetchall()
        return [TransferRequest.from_row(r) for r in rows]

    def by_to_branch_id(self, value: str) -> list[TransferRequest]:
        with branch_db() as db:
            rows = db.execute("SELECT id, copy_id, from_branch_id, to_branch_id, requested_on, status FROM transfers_transfer_requests WHERE to_branch_id = ? ORDER BY id", (value,)).fetchall()
        return [TransferRequest.from_row(r) for r in rows]

    def in_status(self, status: str) -> list[TransferRequest]:
        with branch_db() as db:
            rows = db.execute("SELECT id, copy_id, from_branch_id, to_branch_id, requested_on, status FROM transfers_transfer_requests WHERE status = ? ORDER BY id", (status,)).fetchall()
        return [TransferRequest.from_row(r) for r in rows]

    def set_status(self, transfer_request_id: str, status: str) -> None:
        with branch_db() as db:
            db.execute("UPDATE transfers_transfer_requests SET status = ? WHERE id = ?", (status, transfer_request_id))


class CrateStore:
    """Crate records in table transfers_crates."""

    def add(self, crate: Crate) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO transfers_crates (id, label, van_run_id, from_branch_id, to_branch_id, sealed_on) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                crate.as_row(),
            )

    def get(self, crate_id: str) -> Crate | None:
        with branch_db() as db:
            row = db.execute("SELECT id, label, van_run_id, from_branch_id, to_branch_id, sealed_on FROM transfers_crates WHERE id = ?", (crate_id,)).fetchone()
        return Crate.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[Crate]:
        with branch_db() as db:
            rows = db.execute("SELECT id, label, van_run_id, from_branch_id, to_branch_id, sealed_on FROM transfers_crates ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [Crate.from_row(r) for r in rows]

    def by_van_run_id(self, value: str) -> list[Crate]:
        with branch_db() as db:
            rows = db.execute("SELECT id, label, van_run_id, from_branch_id, to_branch_id, sealed_on FROM transfers_crates WHERE van_run_id = ? ORDER BY id", (value,)).fetchall()
        return [Crate.from_row(r) for r in rows]

    def by_from_branch_id(self, value: str) -> list[Crate]:
        with branch_db() as db:
            rows = db.execute("SELECT id, label, van_run_id, from_branch_id, to_branch_id, sealed_on FROM transfers_crates WHERE from_branch_id = ? ORDER BY id", (value,)).fetchall()
        return [Crate.from_row(r) for r in rows]

    def by_to_branch_id(self, value: str) -> list[Crate]:
        with branch_db() as db:
            rows = db.execute("SELECT id, label, van_run_id, from_branch_id, to_branch_id, sealed_on FROM transfers_crates WHERE to_branch_id = ? ORDER BY id", (value,)).fetchall()
        return [Crate.from_row(r) for r in rows]

    def remove(self, crate_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM transfers_crates WHERE id = ?", (crate_id,))


class CrateLineStore:
    """CrateLine records in table transfers_crate_lines."""

    def add(self, crate_line: CrateLine) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO transfers_crate_lines (id, crate_id, transfer_request_id) "
                "VALUES (?, ?, ?)",
                crate_line.as_row(),
            )

    def get(self, crate_line_id: str) -> CrateLine | None:
        with branch_db() as db:
            row = db.execute("SELECT id, crate_id, transfer_request_id FROM transfers_crate_lines WHERE id = ?", (crate_line_id,)).fetchone()
        return CrateLine.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[CrateLine]:
        with branch_db() as db:
            rows = db.execute("SELECT id, crate_id, transfer_request_id FROM transfers_crate_lines ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [CrateLine.from_row(r) for r in rows]

    def by_crate_id(self, value: str) -> list[CrateLine]:
        with branch_db() as db:
            rows = db.execute("SELECT id, crate_id, transfer_request_id FROM transfers_crate_lines WHERE crate_id = ? ORDER BY id", (value,)).fetchall()
        return [CrateLine.from_row(r) for r in rows]

    def by_transfer_request_id(self, value: str) -> list[CrateLine]:
        with branch_db() as db:
            rows = db.execute("SELECT id, crate_id, transfer_request_id FROM transfers_crate_lines WHERE transfer_request_id = ? ORDER BY id", (value,)).fetchall()
        return [CrateLine.from_row(r) for r in rows]

    def remove(self, crate_line_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM transfers_crate_lines WHERE id = ?", (crate_line_id,))


class CrateReceiptStore:
    """CrateReceipt records in table transfers_crate_receipts."""

    def add(self, crate_receipt: CrateReceipt) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO transfers_crate_receipts (id, crate_id, received_on, lines_found) "
                "VALUES (?, ?, ?, ?)",
                crate_receipt.as_row(),
            )

    def get(self, crate_receipt_id: str) -> CrateReceipt | None:
        with branch_db() as db:
            row = db.execute("SELECT id, crate_id, received_on, lines_found FROM transfers_crate_receipts WHERE id = ?", (crate_receipt_id,)).fetchone()
        return CrateReceipt.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[CrateReceipt]:
        with branch_db() as db:
            rows = db.execute("SELECT id, crate_id, received_on, lines_found FROM transfers_crate_receipts ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [CrateReceipt.from_row(r) for r in rows]

    def by_crate_id(self, value: str) -> list[CrateReceipt]:
        with branch_db() as db:
            rows = db.execute("SELECT id, crate_id, received_on, lines_found FROM transfers_crate_receipts WHERE crate_id = ? ORDER BY id", (value,)).fetchall()
        return [CrateReceipt.from_row(r) for r in rows]

    def remove(self, crate_receipt_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM transfers_crate_receipts WHERE id = ?", (crate_receipt_id,))
