"""Storage of book clubs in the branch database (tables in sql/bookclubs.sql)."""
from loans.bookclubs.models import BookClub, BookSet, SetBooking, ClubMeeting, SetDamageNote
from loans.storage import branch_db


class BookClubStore:
    """BookClub records in table bookclubs_book_clubs."""

    def add(self, book_club: BookClub) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO bookclubs_book_clubs (id, code, label, branch_id, meets_weekday) "
                "VALUES (?, ?, ?, ?, ?)",
                book_club.as_row(),
            )

    def get(self, book_club_id: str) -> BookClub | None:
        with branch_db() as db:
            row = db.execute("SELECT id, code, label, branch_id, meets_weekday FROM bookclubs_book_clubs WHERE id = ?", (book_club_id,)).fetchone()
        return BookClub.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[BookClub]:
        with branch_db() as db:
            rows = db.execute("SELECT id, code, label, branch_id, meets_weekday FROM bookclubs_book_clubs ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [BookClub.from_row(r) for r in rows]

    def by_branch_id(self, value: str) -> list[BookClub]:
        with branch_db() as db:
            rows = db.execute("SELECT id, code, label, branch_id, meets_weekday FROM bookclubs_book_clubs WHERE branch_id = ? ORDER BY id", (value,)).fetchall()
        return [BookClub.from_row(r) for r in rows]

    def remove(self, book_club_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM bookclubs_book_clubs WHERE id = ?", (book_club_id,))


class BookSetStore:
    """BookSet records in table bookclubs_book_sets."""

    def add(self, book_set: BookSet) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO bookclubs_book_sets (id, set_code, edition_id, copies) "
                "VALUES (?, ?, ?, ?)",
                book_set.as_row(),
            )

    def get(self, book_set_id: str) -> BookSet | None:
        with branch_db() as db:
            row = db.execute("SELECT id, set_code, edition_id, copies FROM bookclubs_book_sets WHERE id = ?", (book_set_id,)).fetchone()
        return BookSet.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[BookSet]:
        with branch_db() as db:
            rows = db.execute("SELECT id, set_code, edition_id, copies FROM bookclubs_book_sets ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [BookSet.from_row(r) for r in rows]

    def by_edition_id(self, value: str) -> list[BookSet]:
        with branch_db() as db:
            rows = db.execute("SELECT id, set_code, edition_id, copies FROM bookclubs_book_sets WHERE edition_id = ? ORDER BY id", (value,)).fetchall()
        return [BookSet.from_row(r) for r in rows]

    def remove(self, book_set_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM bookclubs_book_sets WHERE id = ?", (book_set_id,))


class SetBookingStore:
    """SetBooking records in table bookclubs_set_bookings."""

    def add(self, set_booking: SetBooking) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO bookclubs_set_bookings (id, book_set_id, book_club_id, starts_on, ends_on, status) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                set_booking.as_row(),
            )

    def get(self, set_booking_id: str) -> SetBooking | None:
        with branch_db() as db:
            row = db.execute("SELECT id, book_set_id, book_club_id, starts_on, ends_on, status FROM bookclubs_set_bookings WHERE id = ?", (set_booking_id,)).fetchone()
        return SetBooking.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[SetBooking]:
        with branch_db() as db:
            rows = db.execute("SELECT id, book_set_id, book_club_id, starts_on, ends_on, status FROM bookclubs_set_bookings ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [SetBooking.from_row(r) for r in rows]

    def by_book_set_id(self, value: str) -> list[SetBooking]:
        with branch_db() as db:
            rows = db.execute("SELECT id, book_set_id, book_club_id, starts_on, ends_on, status FROM bookclubs_set_bookings WHERE book_set_id = ? ORDER BY id", (value,)).fetchall()
        return [SetBooking.from_row(r) for r in rows]

    def by_book_club_id(self, value: str) -> list[SetBooking]:
        with branch_db() as db:
            rows = db.execute("SELECT id, book_set_id, book_club_id, starts_on, ends_on, status FROM bookclubs_set_bookings WHERE book_club_id = ? ORDER BY id", (value,)).fetchall()
        return [SetBooking.from_row(r) for r in rows]

    def in_status(self, status: str) -> list[SetBooking]:
        with branch_db() as db:
            rows = db.execute("SELECT id, book_set_id, book_club_id, starts_on, ends_on, status FROM bookclubs_set_bookings WHERE status = ? ORDER BY id", (status,)).fetchall()
        return [SetBooking.from_row(r) for r in rows]

    def set_status(self, set_booking_id: str, status: str) -> None:
        with branch_db() as db:
            db.execute("UPDATE bookclubs_set_bookings SET status = ? WHERE id = ?", (status, set_booking_id))


class ClubMeetingStore:
    """ClubMeeting records in table bookclubs_club_meetings."""

    def add(self, club_meeting: ClubMeeting) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO bookclubs_club_meetings (id, book_club_id, met_on, attendees) "
                "VALUES (?, ?, ?, ?)",
                club_meeting.as_row(),
            )

    def get(self, club_meeting_id: str) -> ClubMeeting | None:
        with branch_db() as db:
            row = db.execute("SELECT id, book_club_id, met_on, attendees FROM bookclubs_club_meetings WHERE id = ?", (club_meeting_id,)).fetchone()
        return ClubMeeting.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[ClubMeeting]:
        with branch_db() as db:
            rows = db.execute("SELECT id, book_club_id, met_on, attendees FROM bookclubs_club_meetings ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [ClubMeeting.from_row(r) for r in rows]

    def by_book_club_id(self, value: str) -> list[ClubMeeting]:
        with branch_db() as db:
            rows = db.execute("SELECT id, book_club_id, met_on, attendees FROM bookclubs_club_meetings WHERE book_club_id = ? ORDER BY id", (value,)).fetchall()
        return [ClubMeeting.from_row(r) for r in rows]

    def remove(self, club_meeting_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM bookclubs_club_meetings WHERE id = ?", (club_meeting_id,))


class SetDamageNoteStore:
    """SetDamageNote records in table bookclubs_set_damage_notes."""

    def add(self, set_damage_note: SetDamageNote) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO bookclubs_set_damage_notes (id, book_set_id, noted_on, copies_affected) "
                "VALUES (?, ?, ?, ?)",
                set_damage_note.as_row(),
            )

    def get(self, set_damage_note_id: str) -> SetDamageNote | None:
        with branch_db() as db:
            row = db.execute("SELECT id, book_set_id, noted_on, copies_affected FROM bookclubs_set_damage_notes WHERE id = ?", (set_damage_note_id,)).fetchone()
        return SetDamageNote.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[SetDamageNote]:
        with branch_db() as db:
            rows = db.execute("SELECT id, book_set_id, noted_on, copies_affected FROM bookclubs_set_damage_notes ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [SetDamageNote.from_row(r) for r in rows]

    def by_book_set_id(self, value: str) -> list[SetDamageNote]:
        with branch_db() as db:
            rows = db.execute("SELECT id, book_set_id, noted_on, copies_affected FROM bookclubs_set_damage_notes WHERE book_set_id = ? ORDER BY id", (value,)).fetchall()
        return [SetDamageNote.from_row(r) for r in rows]

    def remove(self, set_damage_note_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM bookclubs_set_damage_notes WHERE id = ?", (set_damage_note_id,))
