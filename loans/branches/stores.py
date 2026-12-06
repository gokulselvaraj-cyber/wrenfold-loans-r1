"""Storage of branches in the branch database (tables in sql/branches.sql)."""
from loans.branches.models import Branch, OpeningSession, Closure, ServiceCounter, MobileStop
from loans.storage import branch_db


class BranchStore:
    """Branch records in table branches_branches."""

    def add(self, branch: Branch) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO branches_branches (id, code, name, region_code, opened_on, floor_area_m2) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                branch.as_row(),
            )

    def get(self, branch_id: str) -> Branch | None:
        with branch_db() as db:
            row = db.execute("SELECT id, code, name, region_code, opened_on, floor_area_m2 FROM branches_branches WHERE id = ?", (branch_id,)).fetchone()
        return Branch.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[Branch]:
        with branch_db() as db:
            rows = db.execute("SELECT id, code, name, region_code, opened_on, floor_area_m2 FROM branches_branches ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [Branch.from_row(r) for r in rows]

    def remove(self, branch_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM branches_branches WHERE id = ?", (branch_id,))


class OpeningSessionStore:
    """OpeningSession records in table branches_opening_sessions."""

    def add(self, opening_session: OpeningSession) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO branches_opening_sessions (id, branch_id, weekday, opens_at, closes_at) "
                "VALUES (?, ?, ?, ?, ?)",
                opening_session.as_row(),
            )

    def get(self, opening_session_id: str) -> OpeningSession | None:
        with branch_db() as db:
            row = db.execute("SELECT id, branch_id, weekday, opens_at, closes_at FROM branches_opening_sessions WHERE id = ?", (opening_session_id,)).fetchone()
        return OpeningSession.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[OpeningSession]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, weekday, opens_at, closes_at FROM branches_opening_sessions ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [OpeningSession.from_row(r) for r in rows]

    def by_branch_id(self, value: str) -> list[OpeningSession]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, weekday, opens_at, closes_at FROM branches_opening_sessions WHERE branch_id = ? ORDER BY id", (value,)).fetchall()
        return [OpeningSession.from_row(r) for r in rows]

    def remove(self, opening_session_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM branches_opening_sessions WHERE id = ?", (opening_session_id,))


class ClosureStore:
    """Closure records in table branches_closures."""

    def add(self, closure: Closure) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO branches_closures (id, branch_id, starts_on, ends_on, reason_code) "
                "VALUES (?, ?, ?, ?, ?)",
                closure.as_row(),
            )

    def get(self, closure_id: str) -> Closure | None:
        with branch_db() as db:
            row = db.execute("SELECT id, branch_id, starts_on, ends_on, reason_code FROM branches_closures WHERE id = ?", (closure_id,)).fetchone()
        return Closure.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[Closure]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, starts_on, ends_on, reason_code FROM branches_closures ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [Closure.from_row(r) for r in rows]

    def by_branch_id(self, value: str) -> list[Closure]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, starts_on, ends_on, reason_code FROM branches_closures WHERE branch_id = ? ORDER BY id", (value,)).fetchall()
        return [Closure.from_row(r) for r in rows]

    def remove(self, closure_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM branches_closures WHERE id = ?", (closure_id,))


class ServiceCounterStore:
    """ServiceCounter records in table branches_service_counters."""

    def add(self, service_counter: ServiceCounter) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO branches_service_counters (id, branch_id, label, self_service) "
                "VALUES (?, ?, ?, ?)",
                service_counter.as_row(),
            )

    def get(self, service_counter_id: str) -> ServiceCounter | None:
        with branch_db() as db:
            row = db.execute("SELECT id, branch_id, label, self_service FROM branches_service_counters WHERE id = ?", (service_counter_id,)).fetchone()
        return ServiceCounter.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[ServiceCounter]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, label, self_service FROM branches_service_counters ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [ServiceCounter.from_row(r) for r in rows]

    def by_branch_id(self, value: str) -> list[ServiceCounter]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, label, self_service FROM branches_service_counters WHERE branch_id = ? ORDER BY id", (value,)).fetchall()
        return [ServiceCounter.from_row(r) for r in rows]

    def remove(self, service_counter_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM branches_service_counters WHERE id = ?", (service_counter_id,))


class MobileStopStore:
    """MobileStop records in table branches_mobile_stops."""

    def add(self, mobile_stop: MobileStop) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO branches_mobile_stops (id, route_code, stop_label, weekday, arrives_at, minutes_parked) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                mobile_stop.as_row(),
            )

    def get(self, mobile_stop_id: str) -> MobileStop | None:
        with branch_db() as db:
            row = db.execute("SELECT id, route_code, stop_label, weekday, arrives_at, minutes_parked FROM branches_mobile_stops WHERE id = ?", (mobile_stop_id,)).fetchone()
        return MobileStop.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[MobileStop]:
        with branch_db() as db:
            rows = db.execute("SELECT id, route_code, stop_label, weekday, arrives_at, minutes_parked FROM branches_mobile_stops ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [MobileStop.from_row(r) for r in rows]

    def remove(self, mobile_stop_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM branches_mobile_stops WHERE id = ?", (mobile_stop_id,))
