"""Storage of stock rotation in the branch database (tables in sql/rotation.sql)."""
from loans.rotation.models import RotationPlan, RotationBatch, RotationLine, WeedingList, WeedingLine
from loans.storage import branch_db


class RotationPlanStore:
    """RotationPlan records in table rotation_rotation_plans."""

    def add(self, rotation_plan: RotationPlan) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO rotation_rotation_plans (id, label, starts_on, ends_on) "
                "VALUES (?, ?, ?, ?)",
                rotation_plan.as_row(),
            )

    def get(self, rotation_plan_id: str) -> RotationPlan | None:
        with branch_db() as db:
            row = db.execute("SELECT id, label, starts_on, ends_on FROM rotation_rotation_plans WHERE id = ?", (rotation_plan_id,)).fetchone()
        return RotationPlan.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[RotationPlan]:
        with branch_db() as db:
            rows = db.execute("SELECT id, label, starts_on, ends_on FROM rotation_rotation_plans ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [RotationPlan.from_row(r) for r in rows]

    def remove(self, rotation_plan_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM rotation_rotation_plans WHERE id = ?", (rotation_plan_id,))


class RotationBatchStore:
    """RotationBatch records in table rotation_rotation_batches."""

    def add(self, rotation_batch: RotationBatch) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO rotation_rotation_batches (id, rotation_plan_id, from_branch_id, to_branch_id, planned_on, status) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                rotation_batch.as_row(),
            )

    def get(self, rotation_batch_id: str) -> RotationBatch | None:
        with branch_db() as db:
            row = db.execute("SELECT id, rotation_plan_id, from_branch_id, to_branch_id, planned_on, status FROM rotation_rotation_batches WHERE id = ?", (rotation_batch_id,)).fetchone()
        return RotationBatch.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[RotationBatch]:
        with branch_db() as db:
            rows = db.execute("SELECT id, rotation_plan_id, from_branch_id, to_branch_id, planned_on, status FROM rotation_rotation_batches ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [RotationBatch.from_row(r) for r in rows]

    def by_rotation_plan_id(self, value: str) -> list[RotationBatch]:
        with branch_db() as db:
            rows = db.execute("SELECT id, rotation_plan_id, from_branch_id, to_branch_id, planned_on, status FROM rotation_rotation_batches WHERE rotation_plan_id = ? ORDER BY id", (value,)).fetchall()
        return [RotationBatch.from_row(r) for r in rows]

    def by_from_branch_id(self, value: str) -> list[RotationBatch]:
        with branch_db() as db:
            rows = db.execute("SELECT id, rotation_plan_id, from_branch_id, to_branch_id, planned_on, status FROM rotation_rotation_batches WHERE from_branch_id = ? ORDER BY id", (value,)).fetchall()
        return [RotationBatch.from_row(r) for r in rows]

    def by_to_branch_id(self, value: str) -> list[RotationBatch]:
        with branch_db() as db:
            rows = db.execute("SELECT id, rotation_plan_id, from_branch_id, to_branch_id, planned_on, status FROM rotation_rotation_batches WHERE to_branch_id = ? ORDER BY id", (value,)).fetchall()
        return [RotationBatch.from_row(r) for r in rows]

    def in_status(self, status: str) -> list[RotationBatch]:
        with branch_db() as db:
            rows = db.execute("SELECT id, rotation_plan_id, from_branch_id, to_branch_id, planned_on, status FROM rotation_rotation_batches WHERE status = ? ORDER BY id", (status,)).fetchall()
        return [RotationBatch.from_row(r) for r in rows]

    def set_status(self, rotation_batch_id: str, status: str) -> None:
        with branch_db() as db:
            db.execute("UPDATE rotation_rotation_batches SET status = ? WHERE id = ?", (status, rotation_batch_id))


class RotationLineStore:
    """RotationLine records in table rotation_rotation_lines."""

    def add(self, rotation_line: RotationLine) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO rotation_rotation_lines (id, rotation_batch_id, copy_id) "
                "VALUES (?, ?, ?)",
                rotation_line.as_row(),
            )

    def get(self, rotation_line_id: str) -> RotationLine | None:
        with branch_db() as db:
            row = db.execute("SELECT id, rotation_batch_id, copy_id FROM rotation_rotation_lines WHERE id = ?", (rotation_line_id,)).fetchone()
        return RotationLine.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[RotationLine]:
        with branch_db() as db:
            rows = db.execute("SELECT id, rotation_batch_id, copy_id FROM rotation_rotation_lines ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [RotationLine.from_row(r) for r in rows]

    def by_rotation_batch_id(self, value: str) -> list[RotationLine]:
        with branch_db() as db:
            rows = db.execute("SELECT id, rotation_batch_id, copy_id FROM rotation_rotation_lines WHERE rotation_batch_id = ? ORDER BY id", (value,)).fetchall()
        return [RotationLine.from_row(r) for r in rows]

    def by_copy_id(self, value: str) -> list[RotationLine]:
        with branch_db() as db:
            rows = db.execute("SELECT id, rotation_batch_id, copy_id FROM rotation_rotation_lines WHERE copy_id = ? ORDER BY id", (value,)).fetchall()
        return [RotationLine.from_row(r) for r in rows]

    def remove(self, rotation_line_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM rotation_rotation_lines WHERE id = ?", (rotation_line_id,))


class WeedingListStore:
    """WeedingList records in table rotation_weeding_lists."""

    def add(self, weeding_list: WeedingList) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO rotation_weeding_lists (id, branch_id, prepared_on, status) "
                "VALUES (?, ?, ?, ?)",
                weeding_list.as_row(),
            )

    def get(self, weeding_list_id: str) -> WeedingList | None:
        with branch_db() as db:
            row = db.execute("SELECT id, branch_id, prepared_on, status FROM rotation_weeding_lists WHERE id = ?", (weeding_list_id,)).fetchone()
        return WeedingList.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[WeedingList]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, prepared_on, status FROM rotation_weeding_lists ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [WeedingList.from_row(r) for r in rows]

    def by_branch_id(self, value: str) -> list[WeedingList]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, prepared_on, status FROM rotation_weeding_lists WHERE branch_id = ? ORDER BY id", (value,)).fetchall()
        return [WeedingList.from_row(r) for r in rows]

    def in_status(self, status: str) -> list[WeedingList]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, prepared_on, status FROM rotation_weeding_lists WHERE status = ? ORDER BY id", (status,)).fetchall()
        return [WeedingList.from_row(r) for r in rows]

    def set_status(self, weeding_list_id: str, status: str) -> None:
        with branch_db() as db:
            db.execute("UPDATE rotation_weeding_lists SET status = ? WHERE id = ?", (status, weeding_list_id))


class WeedingLineStore:
    """WeedingLine records in table rotation_weeding_lines."""

    def add(self, weeding_line: WeedingLine) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO rotation_weeding_lines (id, weeding_list_id, copy_id, reason_code) "
                "VALUES (?, ?, ?, ?)",
                weeding_line.as_row(),
            )

    def get(self, weeding_line_id: str) -> WeedingLine | None:
        with branch_db() as db:
            row = db.execute("SELECT id, weeding_list_id, copy_id, reason_code FROM rotation_weeding_lines WHERE id = ?", (weeding_line_id,)).fetchone()
        return WeedingLine.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[WeedingLine]:
        with branch_db() as db:
            rows = db.execute("SELECT id, weeding_list_id, copy_id, reason_code FROM rotation_weeding_lines ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [WeedingLine.from_row(r) for r in rows]

    def by_weeding_list_id(self, value: str) -> list[WeedingLine]:
        with branch_db() as db:
            rows = db.execute("SELECT id, weeding_list_id, copy_id, reason_code FROM rotation_weeding_lines WHERE weeding_list_id = ? ORDER BY id", (value,)).fetchall()
        return [WeedingLine.from_row(r) for r in rows]

    def by_copy_id(self, value: str) -> list[WeedingLine]:
        with branch_db() as db:
            rows = db.execute("SELECT id, weeding_list_id, copy_id, reason_code FROM rotation_weeding_lines WHERE copy_id = ? ORDER BY id", (value,)).fetchall()
        return [WeedingLine.from_row(r) for r in rows]

    def remove(self, weeding_line_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM rotation_weeding_lines WHERE id = ?", (weeding_line_id,))
