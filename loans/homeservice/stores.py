"""Storage of home library service in the branch database (tables in sql/homeservice.sql)."""
from loans.homeservice.models import HomeRoute, HomeReaderProfile, HomeVisit, VisitItem, DriverShift
from loans.storage import branch_db


class HomeRouteStore:
    """HomeRoute records in table homeservice_home_routes."""

    def add(self, home_route: HomeRoute) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO homeservice_home_routes (id, code, label, weekday) "
                "VALUES (?, ?, ?, ?)",
                home_route.as_row(),
            )

    def get(self, home_route_id: str) -> HomeRoute | None:
        with branch_db() as db:
            row = db.execute("SELECT id, code, label, weekday FROM homeservice_home_routes WHERE id = ?", (home_route_id,)).fetchone()
        return HomeRoute.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[HomeRoute]:
        with branch_db() as db:
            rows = db.execute("SELECT id, code, label, weekday FROM homeservice_home_routes ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [HomeRoute.from_row(r) for r in rows]

    def remove(self, home_route_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM homeservice_home_routes WHERE id = ?", (home_route_id,))


class HomeReaderProfileStore:
    """HomeReaderProfile records in table homeservice_home_reader_profiles."""

    def add(self, home_reader_profile: HomeReaderProfile) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO homeservice_home_reader_profiles (id, member_id, home_route_id, large_print, audio, items_per_visit) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                home_reader_profile.as_row(),
            )

    def get(self, home_reader_profile_id: str) -> HomeReaderProfile | None:
        with branch_db() as db:
            row = db.execute("SELECT id, member_id, home_route_id, large_print, audio, items_per_visit FROM homeservice_home_reader_profiles WHERE id = ?", (home_reader_profile_id,)).fetchone()
        return HomeReaderProfile.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[HomeReaderProfile]:
        with branch_db() as db:
            rows = db.execute("SELECT id, member_id, home_route_id, large_print, audio, items_per_visit FROM homeservice_home_reader_profiles ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [HomeReaderProfile.from_row(r) for r in rows]

    def by_home_route_id(self, value: str) -> list[HomeReaderProfile]:
        with branch_db() as db:
            rows = db.execute("SELECT id, member_id, home_route_id, large_print, audio, items_per_visit FROM homeservice_home_reader_profiles WHERE home_route_id = ? ORDER BY id", (value,)).fetchall()
        return [HomeReaderProfile.from_row(r) for r in rows]

    def remove(self, home_reader_profile_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM homeservice_home_reader_profiles WHERE id = ?", (home_reader_profile_id,))


class HomeVisitStore:
    """HomeVisit records in table homeservice_home_visits."""

    def add(self, home_visit: HomeVisit) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO homeservice_home_visits (id, home_route_id, home_reader_profile_id, visit_date, status) "
                "VALUES (?, ?, ?, ?, ?)",
                home_visit.as_row(),
            )

    def get(self, home_visit_id: str) -> HomeVisit | None:
        with branch_db() as db:
            row = db.execute("SELECT id, home_route_id, home_reader_profile_id, visit_date, status FROM homeservice_home_visits WHERE id = ?", (home_visit_id,)).fetchone()
        return HomeVisit.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[HomeVisit]:
        with branch_db() as db:
            rows = db.execute("SELECT id, home_route_id, home_reader_profile_id, visit_date, status FROM homeservice_home_visits ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [HomeVisit.from_row(r) for r in rows]

    def by_home_route_id(self, value: str) -> list[HomeVisit]:
        with branch_db() as db:
            rows = db.execute("SELECT id, home_route_id, home_reader_profile_id, visit_date, status FROM homeservice_home_visits WHERE home_route_id = ? ORDER BY id", (value,)).fetchall()
        return [HomeVisit.from_row(r) for r in rows]

    def by_home_reader_profile_id(self, value: str) -> list[HomeVisit]:
        with branch_db() as db:
            rows = db.execute("SELECT id, home_route_id, home_reader_profile_id, visit_date, status FROM homeservice_home_visits WHERE home_reader_profile_id = ? ORDER BY id", (value,)).fetchall()
        return [HomeVisit.from_row(r) for r in rows]

    def in_status(self, status: str) -> list[HomeVisit]:
        with branch_db() as db:
            rows = db.execute("SELECT id, home_route_id, home_reader_profile_id, visit_date, status FROM homeservice_home_visits WHERE status = ? ORDER BY id", (status,)).fetchall()
        return [HomeVisit.from_row(r) for r in rows]

    def set_status(self, home_visit_id: str, status: str) -> None:
        with branch_db() as db:
            db.execute("UPDATE homeservice_home_visits SET status = ? WHERE id = ?", (status, home_visit_id))


class VisitItemStore:
    """VisitItem records in table homeservice_visit_items."""

    def add(self, visit_item: VisitItem) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO homeservice_visit_items (id, home_visit_id, copy_id) "
                "VALUES (?, ?, ?)",
                visit_item.as_row(),
            )

    def get(self, visit_item_id: str) -> VisitItem | None:
        with branch_db() as db:
            row = db.execute("SELECT id, home_visit_id, copy_id FROM homeservice_visit_items WHERE id = ?", (visit_item_id,)).fetchone()
        return VisitItem.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[VisitItem]:
        with branch_db() as db:
            rows = db.execute("SELECT id, home_visit_id, copy_id FROM homeservice_visit_items ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [VisitItem.from_row(r) for r in rows]

    def by_home_visit_id(self, value: str) -> list[VisitItem]:
        with branch_db() as db:
            rows = db.execute("SELECT id, home_visit_id, copy_id FROM homeservice_visit_items WHERE home_visit_id = ? ORDER BY id", (value,)).fetchall()
        return [VisitItem.from_row(r) for r in rows]

    def by_copy_id(self, value: str) -> list[VisitItem]:
        with branch_db() as db:
            rows = db.execute("SELECT id, home_visit_id, copy_id FROM homeservice_visit_items WHERE copy_id = ? ORDER BY id", (value,)).fetchall()
        return [VisitItem.from_row(r) for r in rows]

    def remove(self, visit_item_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM homeservice_visit_items WHERE id = ?", (visit_item_id,))


class DriverShiftStore:
    """DriverShift records in table homeservice_driver_shifts."""

    def add(self, driver_shift: DriverShift) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO homeservice_driver_shifts (id, home_route_id, shift_date, starts_at, stops_planned) "
                "VALUES (?, ?, ?, ?, ?)",
                driver_shift.as_row(),
            )

    def get(self, driver_shift_id: str) -> DriverShift | None:
        with branch_db() as db:
            row = db.execute("SELECT id, home_route_id, shift_date, starts_at, stops_planned FROM homeservice_driver_shifts WHERE id = ?", (driver_shift_id,)).fetchone()
        return DriverShift.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[DriverShift]:
        with branch_db() as db:
            rows = db.execute("SELECT id, home_route_id, shift_date, starts_at, stops_planned FROM homeservice_driver_shifts ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [DriverShift.from_row(r) for r in rows]

    def by_home_route_id(self, value: str) -> list[DriverShift]:
        with branch_db() as db:
            rows = db.execute("SELECT id, home_route_id, shift_date, starts_at, stops_planned FROM homeservice_driver_shifts WHERE home_route_id = ? ORDER BY id", (value,)).fetchall()
        return [DriverShift.from_row(r) for r in rows]

    def remove(self, driver_shift_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM homeservice_driver_shifts WHERE id = ?", (driver_shift_id,))
