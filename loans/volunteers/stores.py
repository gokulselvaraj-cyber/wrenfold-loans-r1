"""Storage of volunteers in the branch database (tables in sql/volunteers.sql)."""
from loans.volunteers.models import VolunteerRole, VolunteerShift, ShiftSignup, TrainingModule, TrainingRecord
from loans.storage import branch_db


class VolunteerRoleStore:
    """VolunteerRole records in table volunteers_volunteer_roles."""

    def add(self, volunteer_role: VolunteerRole) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO volunteers_volunteer_roles (id, code, label, needs_check) "
                "VALUES (?, ?, ?, ?)",
                volunteer_role.as_row(),
            )

    def get(self, volunteer_role_id: str) -> VolunteerRole | None:
        with branch_db() as db:
            row = db.execute("SELECT id, code, label, needs_check FROM volunteers_volunteer_roles WHERE id = ?", (volunteer_role_id,)).fetchone()
        return VolunteerRole.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[VolunteerRole]:
        with branch_db() as db:
            rows = db.execute("SELECT id, code, label, needs_check FROM volunteers_volunteer_roles ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [VolunteerRole.from_row(r) for r in rows]

    def remove(self, volunteer_role_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM volunteers_volunteer_roles WHERE id = ?", (volunteer_role_id,))


class VolunteerShiftStore:
    """VolunteerShift records in table volunteers_volunteer_shifts."""

    def add(self, volunteer_shift: VolunteerShift) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO volunteers_volunteer_shifts (id, volunteer_role_id, branch_id, shift_date, starts_at, hours) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                volunteer_shift.as_row(),
            )

    def get(self, volunteer_shift_id: str) -> VolunteerShift | None:
        with branch_db() as db:
            row = db.execute("SELECT id, volunteer_role_id, branch_id, shift_date, starts_at, hours FROM volunteers_volunteer_shifts WHERE id = ?", (volunteer_shift_id,)).fetchone()
        return VolunteerShift.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[VolunteerShift]:
        with branch_db() as db:
            rows = db.execute("SELECT id, volunteer_role_id, branch_id, shift_date, starts_at, hours FROM volunteers_volunteer_shifts ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [VolunteerShift.from_row(r) for r in rows]

    def by_volunteer_role_id(self, value: str) -> list[VolunteerShift]:
        with branch_db() as db:
            rows = db.execute("SELECT id, volunteer_role_id, branch_id, shift_date, starts_at, hours FROM volunteers_volunteer_shifts WHERE volunteer_role_id = ? ORDER BY id", (value,)).fetchall()
        return [VolunteerShift.from_row(r) for r in rows]

    def by_branch_id(self, value: str) -> list[VolunteerShift]:
        with branch_db() as db:
            rows = db.execute("SELECT id, volunteer_role_id, branch_id, shift_date, starts_at, hours FROM volunteers_volunteer_shifts WHERE branch_id = ? ORDER BY id", (value,)).fetchall()
        return [VolunteerShift.from_row(r) for r in rows]

    def remove(self, volunteer_shift_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM volunteers_volunteer_shifts WHERE id = ?", (volunteer_shift_id,))


class ShiftSignupStore:
    """ShiftSignup records in table volunteers_shift_signups."""

    def add(self, shift_signup: ShiftSignup) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO volunteers_shift_signups (id, volunteer_shift_id, volunteer_ref, signed_up_on) "
                "VALUES (?, ?, ?, ?)",
                shift_signup.as_row(),
            )

    def get(self, shift_signup_id: str) -> ShiftSignup | None:
        with branch_db() as db:
            row = db.execute("SELECT id, volunteer_shift_id, volunteer_ref, signed_up_on FROM volunteers_shift_signups WHERE id = ?", (shift_signup_id,)).fetchone()
        return ShiftSignup.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[ShiftSignup]:
        with branch_db() as db:
            rows = db.execute("SELECT id, volunteer_shift_id, volunteer_ref, signed_up_on FROM volunteers_shift_signups ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [ShiftSignup.from_row(r) for r in rows]

    def by_volunteer_shift_id(self, value: str) -> list[ShiftSignup]:
        with branch_db() as db:
            rows = db.execute("SELECT id, volunteer_shift_id, volunteer_ref, signed_up_on FROM volunteers_shift_signups WHERE volunteer_shift_id = ? ORDER BY id", (value,)).fetchall()
        return [ShiftSignup.from_row(r) for r in rows]

    def remove(self, shift_signup_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM volunteers_shift_signups WHERE id = ?", (shift_signup_id,))


class TrainingModuleStore:
    """TrainingModule records in table volunteers_training_modules."""

    def add(self, training_module: TrainingModule) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO volunteers_training_modules (id, code, label, valid_months) "
                "VALUES (?, ?, ?, ?)",
                training_module.as_row(),
            )

    def get(self, training_module_id: str) -> TrainingModule | None:
        with branch_db() as db:
            row = db.execute("SELECT id, code, label, valid_months FROM volunteers_training_modules WHERE id = ?", (training_module_id,)).fetchone()
        return TrainingModule.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[TrainingModule]:
        with branch_db() as db:
            rows = db.execute("SELECT id, code, label, valid_months FROM volunteers_training_modules ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [TrainingModule.from_row(r) for r in rows]

    def remove(self, training_module_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM volunteers_training_modules WHERE id = ?", (training_module_id,))


class TrainingRecordStore:
    """TrainingRecord records in table volunteers_training_records."""

    def add(self, training_record: TrainingRecord) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO volunteers_training_records (id, training_module_id, volunteer_ref, completed_on) "
                "VALUES (?, ?, ?, ?)",
                training_record.as_row(),
            )

    def get(self, training_record_id: str) -> TrainingRecord | None:
        with branch_db() as db:
            row = db.execute("SELECT id, training_module_id, volunteer_ref, completed_on FROM volunteers_training_records WHERE id = ?", (training_record_id,)).fetchone()
        return TrainingRecord.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[TrainingRecord]:
        with branch_db() as db:
            rows = db.execute("SELECT id, training_module_id, volunteer_ref, completed_on FROM volunteers_training_records ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [TrainingRecord.from_row(r) for r in rows]

    def by_training_module_id(self, value: str) -> list[TrainingRecord]:
        with branch_db() as db:
            rows = db.execute("SELECT id, training_module_id, volunteer_ref, completed_on FROM volunteers_training_records WHERE training_module_id = ? ORDER BY id", (value,)).fetchall()
        return [TrainingRecord.from_row(r) for r in rows]

    def remove(self, training_record_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM volunteers_training_records WHERE id = ?", (training_record_id,))
