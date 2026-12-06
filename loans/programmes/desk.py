"""What the desks can do with programmes; every change is checked against its rules first."""
from loans.branches.desk import BranchesDesk
from loans.programmes.errors import ProgrammesNotFound
from loans.programmes.models import Venue, Programme, ProgrammeSession, ProgrammeBooking, SessionFeedback
from loans.programmes.rules import check_max_bookings_per_session, check_max_programme_days, check_programme_booking_move
from loans.programmes.stores import VenueStore, ProgrammeStore, ProgrammeSessionStore, ProgrammeBookingStore, SessionFeedbackStore


class ProgrammesDesk:
    """Operations on programmes."""

    def __init__(self) -> None:
        self.venues = VenueStore()
        self.programmes = ProgrammeStore()
        self.programme_sessions = ProgrammeSessionStore()
        self.programme_bookings = ProgrammeBookingStore()
        self.session_feedback = SessionFeedbackStore()
        self.branches_desk = BranchesDesk()

    def add_venue(self, venue: Venue) -> Venue:
        """Check and store a new venue."""
        venue.check()
        self.branches_desk.find_branch(venue.branch_id)
        self.venues.add(venue)
        return venue

    def find_venue(self, venue_id: str) -> Venue:
        """The venue with this id."""
        venue = self.venues.get(venue_id)
        if venue is None:
            raise ProgrammesNotFound("venue", venue_id)
        return venue

    def list_venues(self, limit: int = 100, offset: int = 0) -> list[Venue]:
        """One page of venues, in id order."""
        return self.venues.page(limit, offset)

    def venues_for_branch_id(self, value: str) -> list[Venue]:
        """The venues whose branch_id is the given id."""
        return self.venues.by_branch_id(value)

    def remove_venue(self, venue_id: str) -> None:
        """Delete a venue that exists."""
        self.find_venue(venue_id)
        self.venues.remove(venue_id)

    def add_programme(self, programme: Programme) -> Programme:
        """Check and store a new programme."""
        programme.check()
        self.branches_desk.find_branch(programme.branch_id)
        check_max_programme_days(programme)
        self.programmes.add(programme)
        return programme

    def find_programme(self, programme_id: str) -> Programme:
        """The programme with this id."""
        programme = self.programmes.get(programme_id)
        if programme is None:
            raise ProgrammesNotFound("programme", programme_id)
        return programme

    def list_programmes(self, limit: int = 100, offset: int = 0) -> list[Programme]:
        """One page of programmes, in id order."""
        return self.programmes.page(limit, offset)

    def programmes_for_branch_id(self, value: str) -> list[Programme]:
        """The programmes whose branch_id is the given id."""
        return self.programmes.by_branch_id(value)

    def remove_programme(self, programme_id: str) -> None:
        """Delete a programme that exists."""
        self.find_programme(programme_id)
        self.programmes.remove(programme_id)

    def add_programme_session(self, programme_session: ProgrammeSession) -> ProgrammeSession:
        """Check and store a new programme session."""
        programme_session.check()
        self.find_programme(programme_session.programme_id)
        self.find_venue(programme_session.venue_id)
        self.programme_sessions.add(programme_session)
        return programme_session

    def find_programme_session(self, programme_session_id: str) -> ProgrammeSession:
        """The programme session with this id."""
        programme_session = self.programme_sessions.get(programme_session_id)
        if programme_session is None:
            raise ProgrammesNotFound("programme session", programme_session_id)
        return programme_session

    def list_programme_sessions(self, limit: int = 100, offset: int = 0) -> list[ProgrammeSession]:
        """One page of programme sessions, in id order."""
        return self.programme_sessions.page(limit, offset)

    def programme_sessions_for_programme_id(self, value: str) -> list[ProgrammeSession]:
        """The programme sessions whose programme_id is the given id."""
        return self.programme_sessions.by_programme_id(value)

    def programme_sessions_for_venue_id(self, value: str) -> list[ProgrammeSession]:
        """The programme sessions whose venue_id is the given id."""
        return self.programme_sessions.by_venue_id(value)

    def remove_programme_session(self, programme_session_id: str) -> None:
        """Delete a programme session that exists."""
        self.find_programme_session(programme_session_id)
        self.programme_sessions.remove(programme_session_id)

    def add_programme_booking(self, programme_booking: ProgrammeBooking) -> ProgrammeBooking:
        """Check and store a new programme booking."""
        programme_booking.check()
        self.find_programme_session(programme_booking.programme_session_id)
        counted = [x for x in self.programme_bookings.by_programme_session_id(programme_booking.programme_session_id) if x.status in ('booked', 'attended',)]
        check_max_bookings_per_session(len(counted))
        self.programme_bookings.add(programme_booking)
        return programme_booking

    def find_programme_booking(self, programme_booking_id: str) -> ProgrammeBooking:
        """The programme booking with this id."""
        programme_booking = self.programme_bookings.get(programme_booking_id)
        if programme_booking is None:
            raise ProgrammesNotFound("programme booking", programme_booking_id)
        return programme_booking

    def list_programme_bookings(self, limit: int = 100, offset: int = 0) -> list[ProgrammeBooking]:
        """One page of programme bookings, in id order."""
        return self.programme_bookings.page(limit, offset)

    def programme_bookings_for_programme_session_id(self, value: str) -> list[ProgrammeBooking]:
        """The programme bookings whose programme_session_id is the given id."""
        return self.programme_bookings.by_programme_session_id(value)

    def move_programme_booking(self, programme_booking_id: str, wanted: str) -> ProgrammeBooking:
        """Move a programme booking to another status, if the move is allowed."""
        programme_booking = self.find_programme_booking(programme_booking_id)
        check_programme_booking_move(programme_booking.status, wanted)
        self.programme_bookings.set_status(programme_booking_id, wanted)
        programme_booking.status = wanted
        return programme_booking

    def add_session_feedback(self, session_feedback: SessionFeedback) -> SessionFeedback:
        """Check and store a new session feedback."""
        session_feedback.check()
        self.find_programme_session(session_feedback.programme_session_id)
        self.session_feedback.add(session_feedback)
        return session_feedback

    def find_session_feedback(self, session_feedback_id: str) -> SessionFeedback:
        """The session feedback with this id."""
        session_feedback = self.session_feedback.get(session_feedback_id)
        if session_feedback is None:
            raise ProgrammesNotFound("session feedback", session_feedback_id)
        return session_feedback

    def list_session_feedback(self, limit: int = 100, offset: int = 0) -> list[SessionFeedback]:
        """One page of session feedback, in id order."""
        return self.session_feedback.page(limit, offset)

    def session_feedback_for_programme_session_id(self, value: str) -> list[SessionFeedback]:
        """The session feedback whose programme_session_id is the given id."""
        return self.session_feedback.by_programme_session_id(value)

    def remove_session_feedback(self, session_feedback_id: str) -> None:
        """Delete a session feedback that exists."""
        self.find_session_feedback(session_feedback_id)
        self.session_feedback.remove(session_feedback_id)
