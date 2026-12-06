"""Storage of programmes in the branch database (tables in sql/programmes.sql)."""
from loans.programmes.models import Venue, Programme, ProgrammeSession, ProgrammeBooking, SessionFeedback
from loans.storage import branch_db


class VenueStore:
    """Venue records in table programmes_venues."""

    def add(self, venue: Venue) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO programmes_venues (id, branch_id, label, seats) "
                "VALUES (?, ?, ?, ?)",
                venue.as_row(),
            )

    def get(self, venue_id: str) -> Venue | None:
        with branch_db() as db:
            row = db.execute("SELECT id, branch_id, label, seats FROM programmes_venues WHERE id = ?", (venue_id,)).fetchone()
        return Venue.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[Venue]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, label, seats FROM programmes_venues ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [Venue.from_row(r) for r in rows]

    def by_branch_id(self, value: str) -> list[Venue]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, label, seats FROM programmes_venues WHERE branch_id = ? ORDER BY id", (value,)).fetchall()
        return [Venue.from_row(r) for r in rows]

    def remove(self, venue_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM programmes_venues WHERE id = ?", (venue_id,))


class ProgrammeStore:
    """Programme records in table programmes_programmes."""

    def add(self, programme: Programme) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO programmes_programmes (id, title, audience_code, branch_id, starts_on, ends_on) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                programme.as_row(),
            )

    def get(self, programme_id: str) -> Programme | None:
        with branch_db() as db:
            row = db.execute("SELECT id, title, audience_code, branch_id, starts_on, ends_on FROM programmes_programmes WHERE id = ?", (programme_id,)).fetchone()
        return Programme.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[Programme]:
        with branch_db() as db:
            rows = db.execute("SELECT id, title, audience_code, branch_id, starts_on, ends_on FROM programmes_programmes ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [Programme.from_row(r) for r in rows]

    def by_branch_id(self, value: str) -> list[Programme]:
        with branch_db() as db:
            rows = db.execute("SELECT id, title, audience_code, branch_id, starts_on, ends_on FROM programmes_programmes WHERE branch_id = ? ORDER BY id", (value,)).fetchall()
        return [Programme.from_row(r) for r in rows]

    def remove(self, programme_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM programmes_programmes WHERE id = ?", (programme_id,))


class ProgrammeSessionStore:
    """ProgrammeSession records in table programmes_programme_sessions."""

    def add(self, programme_session: ProgrammeSession) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO programmes_programme_sessions (id, programme_id, venue_id, held_on, starts_at, capacity) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                programme_session.as_row(),
            )

    def get(self, programme_session_id: str) -> ProgrammeSession | None:
        with branch_db() as db:
            row = db.execute("SELECT id, programme_id, venue_id, held_on, starts_at, capacity FROM programmes_programme_sessions WHERE id = ?", (programme_session_id,)).fetchone()
        return ProgrammeSession.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[ProgrammeSession]:
        with branch_db() as db:
            rows = db.execute("SELECT id, programme_id, venue_id, held_on, starts_at, capacity FROM programmes_programme_sessions ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [ProgrammeSession.from_row(r) for r in rows]

    def by_programme_id(self, value: str) -> list[ProgrammeSession]:
        with branch_db() as db:
            rows = db.execute("SELECT id, programme_id, venue_id, held_on, starts_at, capacity FROM programmes_programme_sessions WHERE programme_id = ? ORDER BY id", (value,)).fetchall()
        return [ProgrammeSession.from_row(r) for r in rows]

    def by_venue_id(self, value: str) -> list[ProgrammeSession]:
        with branch_db() as db:
            rows = db.execute("SELECT id, programme_id, venue_id, held_on, starts_at, capacity FROM programmes_programme_sessions WHERE venue_id = ? ORDER BY id", (value,)).fetchall()
        return [ProgrammeSession.from_row(r) for r in rows]

    def remove(self, programme_session_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM programmes_programme_sessions WHERE id = ?", (programme_session_id,))


class ProgrammeBookingStore:
    """ProgrammeBooking records in table programmes_programme_bookings."""

    def add(self, programme_booking: ProgrammeBooking) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO programmes_programme_bookings (id, programme_session_id, member_id, booked_on, status) "
                "VALUES (?, ?, ?, ?, ?)",
                programme_booking.as_row(),
            )

    def get(self, programme_booking_id: str) -> ProgrammeBooking | None:
        with branch_db() as db:
            row = db.execute("SELECT id, programme_session_id, member_id, booked_on, status FROM programmes_programme_bookings WHERE id = ?", (programme_booking_id,)).fetchone()
        return ProgrammeBooking.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[ProgrammeBooking]:
        with branch_db() as db:
            rows = db.execute("SELECT id, programme_session_id, member_id, booked_on, status FROM programmes_programme_bookings ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [ProgrammeBooking.from_row(r) for r in rows]

    def by_programme_session_id(self, value: str) -> list[ProgrammeBooking]:
        with branch_db() as db:
            rows = db.execute("SELECT id, programme_session_id, member_id, booked_on, status FROM programmes_programme_bookings WHERE programme_session_id = ? ORDER BY id", (value,)).fetchall()
        return [ProgrammeBooking.from_row(r) for r in rows]

    def in_status(self, status: str) -> list[ProgrammeBooking]:
        with branch_db() as db:
            rows = db.execute("SELECT id, programme_session_id, member_id, booked_on, status FROM programmes_programme_bookings WHERE status = ? ORDER BY id", (status,)).fetchall()
        return [ProgrammeBooking.from_row(r) for r in rows]

    def set_status(self, programme_booking_id: str, status: str) -> None:
        with branch_db() as db:
            db.execute("UPDATE programmes_programme_bookings SET status = ? WHERE id = ?", (status, programme_booking_id))


class SessionFeedbackStore:
    """SessionFeedback records in table programmes_session_feedback."""

    def add(self, session_feedback: SessionFeedback) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO programmes_session_feedback (id, programme_session_id, score, comment_code) "
                "VALUES (?, ?, ?, ?)",
                session_feedback.as_row(),
            )

    def get(self, session_feedback_id: str) -> SessionFeedback | None:
        with branch_db() as db:
            row = db.execute("SELECT id, programme_session_id, score, comment_code FROM programmes_session_feedback WHERE id = ?", (session_feedback_id,)).fetchone()
        return SessionFeedback.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[SessionFeedback]:
        with branch_db() as db:
            rows = db.execute("SELECT id, programme_session_id, score, comment_code FROM programmes_session_feedback ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [SessionFeedback.from_row(r) for r in rows]

    def by_programme_session_id(self, value: str) -> list[SessionFeedback]:
        with branch_db() as db:
            rows = db.execute("SELECT id, programme_session_id, score, comment_code FROM programmes_session_feedback WHERE programme_session_id = ? ORDER BY id", (value,)).fetchall()
        return [SessionFeedback.from_row(r) for r in rows]

    def remove(self, session_feedback_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM programmes_session_feedback WHERE id = ?", (session_feedback_id,))
