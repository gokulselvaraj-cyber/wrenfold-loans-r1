"""Storage of digital lending in the branch database (tables in sql/digital.sql)."""
from loans.digital.models import DigitalLicence, DigitalLending, ReaderDevice, LicenceWaitlist, LicenceUsage
from loans.storage import branch_db


class DigitalLicenceStore:
    """DigitalLicence records in table digital_digital_licences."""

    def add(self, digital_licence: DigitalLicence) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO digital_digital_licences (id, edition_id, supplier_id, model_code, concurrent_readers, expires_on) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                digital_licence.as_row(),
            )

    def get(self, digital_licence_id: str) -> DigitalLicence | None:
        with branch_db() as db:
            row = db.execute("SELECT id, edition_id, supplier_id, model_code, concurrent_readers, expires_on FROM digital_digital_licences WHERE id = ?", (digital_licence_id,)).fetchone()
        return DigitalLicence.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[DigitalLicence]:
        with branch_db() as db:
            rows = db.execute("SELECT id, edition_id, supplier_id, model_code, concurrent_readers, expires_on FROM digital_digital_licences ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [DigitalLicence.from_row(r) for r in rows]

    def by_edition_id(self, value: str) -> list[DigitalLicence]:
        with branch_db() as db:
            rows = db.execute("SELECT id, edition_id, supplier_id, model_code, concurrent_readers, expires_on FROM digital_digital_licences WHERE edition_id = ? ORDER BY id", (value,)).fetchall()
        return [DigitalLicence.from_row(r) for r in rows]

    def by_supplier_id(self, value: str) -> list[DigitalLicence]:
        with branch_db() as db:
            rows = db.execute("SELECT id, edition_id, supplier_id, model_code, concurrent_readers, expires_on FROM digital_digital_licences WHERE supplier_id = ? ORDER BY id", (value,)).fetchall()
        return [DigitalLicence.from_row(r) for r in rows]

    def remove(self, digital_licence_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM digital_digital_licences WHERE id = ?", (digital_licence_id,))


class DigitalLendingStore:
    """DigitalLending records in table digital_digital_lendings."""

    def add(self, digital_lending: DigitalLending) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO digital_digital_lendings (id, digital_licence_id, member_id, started_on, ends_on) "
                "VALUES (?, ?, ?, ?, ?)",
                digital_lending.as_row(),
            )

    def get(self, digital_lending_id: str) -> DigitalLending | None:
        with branch_db() as db:
            row = db.execute("SELECT id, digital_licence_id, member_id, started_on, ends_on FROM digital_digital_lendings WHERE id = ?", (digital_lending_id,)).fetchone()
        return DigitalLending.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[DigitalLending]:
        with branch_db() as db:
            rows = db.execute("SELECT id, digital_licence_id, member_id, started_on, ends_on FROM digital_digital_lendings ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [DigitalLending.from_row(r) for r in rows]

    def by_digital_licence_id(self, value: str) -> list[DigitalLending]:
        with branch_db() as db:
            rows = db.execute("SELECT id, digital_licence_id, member_id, started_on, ends_on FROM digital_digital_lendings WHERE digital_licence_id = ? ORDER BY id", (value,)).fetchall()
        return [DigitalLending.from_row(r) for r in rows]

    def remove(self, digital_lending_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM digital_digital_lendings WHERE id = ?", (digital_lending_id,))


class ReaderDeviceStore:
    """ReaderDevice records in table digital_reader_devices."""

    def add(self, reader_device: ReaderDevice) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO digital_reader_devices (id, member_id, platform_code, registered_on) "
                "VALUES (?, ?, ?, ?)",
                reader_device.as_row(),
            )

    def get(self, reader_device_id: str) -> ReaderDevice | None:
        with branch_db() as db:
            row = db.execute("SELECT id, member_id, platform_code, registered_on FROM digital_reader_devices WHERE id = ?", (reader_device_id,)).fetchone()
        return ReaderDevice.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[ReaderDevice]:
        with branch_db() as db:
            rows = db.execute("SELECT id, member_id, platform_code, registered_on FROM digital_reader_devices ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [ReaderDevice.from_row(r) for r in rows]

    def by_member_id(self, value: str) -> list[ReaderDevice]:
        with branch_db() as db:
            rows = db.execute("SELECT id, member_id, platform_code, registered_on FROM digital_reader_devices WHERE member_id = ? ORDER BY id", (value,)).fetchall()
        return [ReaderDevice.from_row(r) for r in rows]

    def remove(self, reader_device_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM digital_reader_devices WHERE id = ?", (reader_device_id,))


class LicenceWaitlistStore:
    """LicenceWaitlist records in table digital_licence_waitlists."""

    def add(self, licence_waitlist: LicenceWaitlist) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO digital_licence_waitlists (id, digital_licence_id, member_id, joined_on) "
                "VALUES (?, ?, ?, ?)",
                licence_waitlist.as_row(),
            )

    def get(self, licence_waitlist_id: str) -> LicenceWaitlist | None:
        with branch_db() as db:
            row = db.execute("SELECT id, digital_licence_id, member_id, joined_on FROM digital_licence_waitlists WHERE id = ?", (licence_waitlist_id,)).fetchone()
        return LicenceWaitlist.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[LicenceWaitlist]:
        with branch_db() as db:
            rows = db.execute("SELECT id, digital_licence_id, member_id, joined_on FROM digital_licence_waitlists ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [LicenceWaitlist.from_row(r) for r in rows]

    def by_digital_licence_id(self, value: str) -> list[LicenceWaitlist]:
        with branch_db() as db:
            rows = db.execute("SELECT id, digital_licence_id, member_id, joined_on FROM digital_licence_waitlists WHERE digital_licence_id = ? ORDER BY id", (value,)).fetchall()
        return [LicenceWaitlist.from_row(r) for r in rows]

    def remove(self, licence_waitlist_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM digital_licence_waitlists WHERE id = ?", (licence_waitlist_id,))


class LicenceUsageStore:
    """LicenceUsage records in table digital_licence_usage."""

    def add(self, licence_usage: LicenceUsage) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO digital_licence_usage (id, digital_licence_id, usage_month, lendings_counted) "
                "VALUES (?, ?, ?, ?)",
                licence_usage.as_row(),
            )

    def get(self, licence_usage_id: str) -> LicenceUsage | None:
        with branch_db() as db:
            row = db.execute("SELECT id, digital_licence_id, usage_month, lendings_counted FROM digital_licence_usage WHERE id = ?", (licence_usage_id,)).fetchone()
        return LicenceUsage.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[LicenceUsage]:
        with branch_db() as db:
            rows = db.execute("SELECT id, digital_licence_id, usage_month, lendings_counted FROM digital_licence_usage ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [LicenceUsage.from_row(r) for r in rows]

    def by_digital_licence_id(self, value: str) -> list[LicenceUsage]:
        with branch_db() as db:
            rows = db.execute("SELECT id, digital_licence_id, usage_month, lendings_counted FROM digital_licence_usage WHERE digital_licence_id = ? ORDER BY id", (value,)).fetchall()
        return [LicenceUsage.from_row(r) for r in rows]

    def remove(self, licence_usage_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM digital_licence_usage WHERE id = ?", (licence_usage_id,))
