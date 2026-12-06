"""Storage of public computers in the branch database (tables in sql/publicpc.sql)."""
from loans.publicpc.models import PublicComputer, ComputerBooking, PrintPriceBand, PrintJob, PrintAllowance
from loans.storage import branch_db


class PublicComputerStore:
    """PublicComputer records in table publicpc_public_computers."""

    def add(self, public_computer: PublicComputer) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO publicpc_public_computers (id, branch_id, asset_tag, accessible) "
                "VALUES (?, ?, ?, ?)",
                public_computer.as_row(),
            )

    def get(self, public_computer_id: str) -> PublicComputer | None:
        with branch_db() as db:
            row = db.execute("SELECT id, branch_id, asset_tag, accessible FROM publicpc_public_computers WHERE id = ?", (public_computer_id,)).fetchone()
        return PublicComputer.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[PublicComputer]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, asset_tag, accessible FROM publicpc_public_computers ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [PublicComputer.from_row(r) for r in rows]

    def by_branch_id(self, value: str) -> list[PublicComputer]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, asset_tag, accessible FROM publicpc_public_computers WHERE branch_id = ? ORDER BY id", (value,)).fetchall()
        return [PublicComputer.from_row(r) for r in rows]

    def remove(self, public_computer_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM publicpc_public_computers WHERE id = ?", (public_computer_id,))


class ComputerBookingStore:
    """ComputerBooking records in table publicpc_computer_bookings."""

    def add(self, computer_booking: ComputerBooking) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO publicpc_computer_bookings (id, public_computer_id, member_id, booked_for, starts_at, minutes) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                computer_booking.as_row(),
            )

    def get(self, computer_booking_id: str) -> ComputerBooking | None:
        with branch_db() as db:
            row = db.execute("SELECT id, public_computer_id, member_id, booked_for, starts_at, minutes FROM publicpc_computer_bookings WHERE id = ?", (computer_booking_id,)).fetchone()
        return ComputerBooking.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[ComputerBooking]:
        with branch_db() as db:
            rows = db.execute("SELECT id, public_computer_id, member_id, booked_for, starts_at, minutes FROM publicpc_computer_bookings ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [ComputerBooking.from_row(r) for r in rows]

    def by_public_computer_id(self, value: str) -> list[ComputerBooking]:
        with branch_db() as db:
            rows = db.execute("SELECT id, public_computer_id, member_id, booked_for, starts_at, minutes FROM publicpc_computer_bookings WHERE public_computer_id = ? ORDER BY id", (value,)).fetchall()
        return [ComputerBooking.from_row(r) for r in rows]

    def remove(self, computer_booking_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM publicpc_computer_bookings WHERE id = ?", (computer_booking_id,))


class PrintPriceBandStore:
    """PrintPriceBand records in table publicpc_print_price_bands."""

    def add(self, print_price_band: PrintPriceBand) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO publicpc_print_price_bands (id, code, label, pence_per_page) "
                "VALUES (?, ?, ?, ?)",
                print_price_band.as_row(),
            )

    def get(self, print_price_band_id: str) -> PrintPriceBand | None:
        with branch_db() as db:
            row = db.execute("SELECT id, code, label, pence_per_page FROM publicpc_print_price_bands WHERE id = ?", (print_price_band_id,)).fetchone()
        return PrintPriceBand.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[PrintPriceBand]:
        with branch_db() as db:
            rows = db.execute("SELECT id, code, label, pence_per_page FROM publicpc_print_price_bands ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [PrintPriceBand.from_row(r) for r in rows]

    def remove(self, print_price_band_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM publicpc_print_price_bands WHERE id = ?", (print_price_band_id,))


class PrintJobStore:
    """PrintJob records in table publicpc_print_jobs."""

    def add(self, print_job: PrintJob) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO publicpc_print_jobs (id, public_computer_id, print_price_band_id, pages, printed_on) "
                "VALUES (?, ?, ?, ?, ?)",
                print_job.as_row(),
            )

    def get(self, print_job_id: str) -> PrintJob | None:
        with branch_db() as db:
            row = db.execute("SELECT id, public_computer_id, print_price_band_id, pages, printed_on FROM publicpc_print_jobs WHERE id = ?", (print_job_id,)).fetchone()
        return PrintJob.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[PrintJob]:
        with branch_db() as db:
            rows = db.execute("SELECT id, public_computer_id, print_price_band_id, pages, printed_on FROM publicpc_print_jobs ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [PrintJob.from_row(r) for r in rows]

    def by_public_computer_id(self, value: str) -> list[PrintJob]:
        with branch_db() as db:
            rows = db.execute("SELECT id, public_computer_id, print_price_band_id, pages, printed_on FROM publicpc_print_jobs WHERE public_computer_id = ? ORDER BY id", (value,)).fetchall()
        return [PrintJob.from_row(r) for r in rows]

    def by_print_price_band_id(self, value: str) -> list[PrintJob]:
        with branch_db() as db:
            rows = db.execute("SELECT id, public_computer_id, print_price_band_id, pages, printed_on FROM publicpc_print_jobs WHERE print_price_band_id = ? ORDER BY id", (value,)).fetchall()
        return [PrintJob.from_row(r) for r in rows]

    def remove(self, print_job_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM publicpc_print_jobs WHERE id = ?", (print_job_id,))


class PrintAllowanceStore:
    """PrintAllowance records in table publicpc_print_allowances."""

    def add(self, print_allowance: PrintAllowance) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO publicpc_print_allowances (id, member_id, allowance_month, free_pages) "
                "VALUES (?, ?, ?, ?)",
                print_allowance.as_row(),
            )

    def get(self, print_allowance_id: str) -> PrintAllowance | None:
        with branch_db() as db:
            row = db.execute("SELECT id, member_id, allowance_month, free_pages FROM publicpc_print_allowances WHERE id = ?", (print_allowance_id,)).fetchone()
        return PrintAllowance.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[PrintAllowance]:
        with branch_db() as db:
            rows = db.execute("SELECT id, member_id, allowance_month, free_pages FROM publicpc_print_allowances ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [PrintAllowance.from_row(r) for r in rows]

    def remove(self, print_allowance_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM publicpc_print_allowances WHERE id = ?", (print_allowance_id,))
