"""What the desks can do with book clubs; every change is checked against its rules first."""
from loans.branches.desk import BranchesDesk
from loans.catalogue.desk import CatalogueDesk
from loans.bookclubs.errors import BookclubsNotFound
from loans.bookclubs.models import BookClub, BookSet, SetBooking, ClubMeeting, SetDamageNote
from loans.bookclubs.rules import check_max_copies_per_book_set, check_max_set_booking_days, check_set_booking_move
from loans.bookclubs.stores import BookClubStore, BookSetStore, SetBookingStore, ClubMeetingStore, SetDamageNoteStore


class BookclubsDesk:
    """Operations on book clubs."""

    def __init__(self) -> None:
        self.book_clubs = BookClubStore()
        self.book_sets = BookSetStore()
        self.set_bookings = SetBookingStore()
        self.club_meetings = ClubMeetingStore()
        self.set_damage_notes = SetDamageNoteStore()
        self.branches_desk = BranchesDesk()
        self.catalogue_desk = CatalogueDesk()

    def add_book_club(self, book_club: BookClub) -> BookClub:
        """Check and store a new book club."""
        book_club.check()
        self.branches_desk.find_branch(book_club.branch_id)
        self.book_clubs.add(book_club)
        return book_club

    def find_book_club(self, book_club_id: str) -> BookClub:
        """The book club with this id."""
        book_club = self.book_clubs.get(book_club_id)
        if book_club is None:
            raise BookclubsNotFound("book club", book_club_id)
        return book_club

    def list_book_clubs(self, limit: int = 100, offset: int = 0) -> list[BookClub]:
        """One page of book clubs, in id order."""
        return self.book_clubs.page(limit, offset)

    def book_clubs_for_branch_id(self, value: str) -> list[BookClub]:
        """The book clubs whose branch_id is the given id."""
        return self.book_clubs.by_branch_id(value)

    def remove_book_club(self, book_club_id: str) -> None:
        """Delete a book club that exists."""
        self.find_book_club(book_club_id)
        self.book_clubs.remove(book_club_id)

    def add_book_set(self, book_set: BookSet) -> BookSet:
        """Check and store a new book set."""
        book_set.check()
        self.catalogue_desk.find_edition(book_set.edition_id)
        check_max_copies_per_book_set(book_set)
        self.book_sets.add(book_set)
        return book_set

    def find_book_set(self, book_set_id: str) -> BookSet:
        """The book set with this id."""
        book_set = self.book_sets.get(book_set_id)
        if book_set is None:
            raise BookclubsNotFound("book set", book_set_id)
        return book_set

    def list_book_sets(self, limit: int = 100, offset: int = 0) -> list[BookSet]:
        """One page of book sets, in id order."""
        return self.book_sets.page(limit, offset)

    def book_sets_for_edition_id(self, value: str) -> list[BookSet]:
        """The book sets whose edition_id is the given id."""
        return self.book_sets.by_edition_id(value)

    def remove_book_set(self, book_set_id: str) -> None:
        """Delete a book set that exists."""
        self.find_book_set(book_set_id)
        self.book_sets.remove(book_set_id)

    def add_set_booking(self, set_booking: SetBooking) -> SetBooking:
        """Check and store a new set booking."""
        set_booking.check()
        self.find_book_set(set_booking.book_set_id)
        self.find_book_club(set_booking.book_club_id)
        check_max_set_booking_days(set_booking)
        self.set_bookings.add(set_booking)
        return set_booking

    def find_set_booking(self, set_booking_id: str) -> SetBooking:
        """The set booking with this id."""
        set_booking = self.set_bookings.get(set_booking_id)
        if set_booking is None:
            raise BookclubsNotFound("set booking", set_booking_id)
        return set_booking

    def list_set_bookings(self, limit: int = 100, offset: int = 0) -> list[SetBooking]:
        """One page of set bookings, in id order."""
        return self.set_bookings.page(limit, offset)

    def set_bookings_for_book_set_id(self, value: str) -> list[SetBooking]:
        """The set bookings whose book_set_id is the given id."""
        return self.set_bookings.by_book_set_id(value)

    def set_bookings_for_book_club_id(self, value: str) -> list[SetBooking]:
        """The set bookings whose book_club_id is the given id."""
        return self.set_bookings.by_book_club_id(value)

    def move_set_booking(self, set_booking_id: str, wanted: str) -> SetBooking:
        """Move a set booking to another status, if the move is allowed."""
        set_booking = self.find_set_booking(set_booking_id)
        check_set_booking_move(set_booking.status, wanted)
        self.set_bookings.set_status(set_booking_id, wanted)
        set_booking.status = wanted
        return set_booking

    def add_club_meeting(self, club_meeting: ClubMeeting) -> ClubMeeting:
        """Check and store a new club meeting."""
        club_meeting.check()
        self.find_book_club(club_meeting.book_club_id)
        self.club_meetings.add(club_meeting)
        return club_meeting

    def find_club_meeting(self, club_meeting_id: str) -> ClubMeeting:
        """The club meeting with this id."""
        club_meeting = self.club_meetings.get(club_meeting_id)
        if club_meeting is None:
            raise BookclubsNotFound("club meeting", club_meeting_id)
        return club_meeting

    def list_club_meetings(self, limit: int = 100, offset: int = 0) -> list[ClubMeeting]:
        """One page of club meetings, in id order."""
        return self.club_meetings.page(limit, offset)

    def club_meetings_for_book_club_id(self, value: str) -> list[ClubMeeting]:
        """The club meetings whose book_club_id is the given id."""
        return self.club_meetings.by_book_club_id(value)

    def remove_club_meeting(self, club_meeting_id: str) -> None:
        """Delete a club meeting that exists."""
        self.find_club_meeting(club_meeting_id)
        self.club_meetings.remove(club_meeting_id)

    def add_set_damage_note(self, set_damage_note: SetDamageNote) -> SetDamageNote:
        """Check and store a new set damage note."""
        set_damage_note.check()
        self.find_book_set(set_damage_note.book_set_id)
        self.set_damage_notes.add(set_damage_note)
        return set_damage_note

    def find_set_damage_note(self, set_damage_note_id: str) -> SetDamageNote:
        """The set damage note with this id."""
        set_damage_note = self.set_damage_notes.get(set_damage_note_id)
        if set_damage_note is None:
            raise BookclubsNotFound("set damage note", set_damage_note_id)
        return set_damage_note

    def list_set_damage_notes(self, limit: int = 100, offset: int = 0) -> list[SetDamageNote]:
        """One page of set damage notes, in id order."""
        return self.set_damage_notes.page(limit, offset)

    def set_damage_notes_for_book_set_id(self, value: str) -> list[SetDamageNote]:
        """The set damage notes whose book_set_id is the given id."""
        return self.set_damage_notes.by_book_set_id(value)

    def remove_set_damage_note(self, set_damage_note_id: str) -> None:
        """Delete a set damage note that exists."""
        self.find_set_damage_note(set_damage_note_id)
        self.set_damage_notes.remove(set_damage_note_id)
