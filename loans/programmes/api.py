"""HTTP endpoints of programmes, mounted under /programmes by loans/app.py."""
from dataclasses import asdict

from fastapi import APIRouter, HTTPException

from loans.programmes.desk import ProgrammesDesk
from loans.programmes.errors import ProgrammesInputError, ProgrammesNotFound, ProgrammesRuleBroken
from loans.programmes.models import Venue, Programme, ProgrammeSession, ProgrammeBooking, SessionFeedback

router = APIRouter()
desk = ProgrammesDesk()


@router.post("/venues", status_code=201)
def create_venue(body: dict) -> dict:
    """Add a venue from the fields in the request body."""
    try:
        venue = desk.add_venue(Venue(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (ProgrammesInputError, ProgrammesRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except ProgrammesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(venue)


@router.get("/venues/{venue_id}")
def read_venue(venue_id: str) -> dict:
    """One venue by id."""
    try:
        return asdict(desk.find_venue(venue_id))
    except ProgrammesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/venues")
def browse_venues(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of venues."""
    return [asdict(x) for x in desk.list_venues(min(limit, 500), max(offset, 0))]


@router.get("/venues/by-branch-id/{value}")
def venues_by_branch_id(value: str) -> list[dict]:
    """The venues that point at one branch."""
    return [asdict(x) for x in desk.venues_for_branch_id(value)]


@router.delete("/venues/{venue_id}", status_code=204)
def delete_venue(venue_id: str) -> None:
    """Delete a venue."""
    try:
        desk.remove_venue(venue_id)
    except ProgrammesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/programmes", status_code=201)
def create_programme(body: dict) -> dict:
    """Add a programme from the fields in the request body."""
    try:
        programme = desk.add_programme(Programme(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (ProgrammesInputError, ProgrammesRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except ProgrammesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(programme)


@router.get("/programmes/{programme_id}")
def read_programme(programme_id: str) -> dict:
    """One programme by id."""
    try:
        return asdict(desk.find_programme(programme_id))
    except ProgrammesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/programmes")
def browse_programmes(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of programmes."""
    return [asdict(x) for x in desk.list_programmes(min(limit, 500), max(offset, 0))]


@router.get("/programmes/by-branch-id/{value}")
def programmes_by_branch_id(value: str) -> list[dict]:
    """The programmes that point at one branch."""
    return [asdict(x) for x in desk.programmes_for_branch_id(value)]


@router.delete("/programmes/{programme_id}", status_code=204)
def delete_programme(programme_id: str) -> None:
    """Delete a programme."""
    try:
        desk.remove_programme(programme_id)
    except ProgrammesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/programme-sessions", status_code=201)
def create_programme_session(body: dict) -> dict:
    """Add a programme session from the fields in the request body."""
    try:
        programme_session = desk.add_programme_session(ProgrammeSession(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (ProgrammesInputError, ProgrammesRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except ProgrammesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(programme_session)


@router.get("/programme-sessions/{programme_session_id}")
def read_programme_session(programme_session_id: str) -> dict:
    """One programme session by id."""
    try:
        return asdict(desk.find_programme_session(programme_session_id))
    except ProgrammesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/programme-sessions")
def browse_programme_sessions(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of programme sessions."""
    return [asdict(x) for x in desk.list_programme_sessions(min(limit, 500), max(offset, 0))]


@router.get("/programme-sessions/by-programme-id/{value}")
def programme_sessions_by_programme_id(value: str) -> list[dict]:
    """The programme sessions that point at one programme."""
    return [asdict(x) for x in desk.programme_sessions_for_programme_id(value)]


@router.get("/programme-sessions/by-venue-id/{value}")
def programme_sessions_by_venue_id(value: str) -> list[dict]:
    """The programme sessions that point at one venue."""
    return [asdict(x) for x in desk.programme_sessions_for_venue_id(value)]


@router.delete("/programme-sessions/{programme_session_id}", status_code=204)
def delete_programme_session(programme_session_id: str) -> None:
    """Delete a programme session."""
    try:
        desk.remove_programme_session(programme_session_id)
    except ProgrammesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/programme-bookings", status_code=201)
def create_programme_booking(body: dict) -> dict:
    """Add a programme booking from the fields in the request body."""
    try:
        programme_booking = desk.add_programme_booking(ProgrammeBooking(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (ProgrammesInputError, ProgrammesRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except ProgrammesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(programme_booking)


@router.get("/programme-bookings/{programme_booking_id}")
def read_programme_booking(programme_booking_id: str) -> dict:
    """One programme booking by id."""
    try:
        return asdict(desk.find_programme_booking(programme_booking_id))
    except ProgrammesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/programme-bookings")
def browse_programme_bookings(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of programme bookings."""
    return [asdict(x) for x in desk.list_programme_bookings(min(limit, 500), max(offset, 0))]


@router.get("/programme-bookings/by-programme-session-id/{value}")
def programme_bookings_by_programme_session_id(value: str) -> list[dict]:
    """The programme bookings that point at one programme session."""
    return [asdict(x) for x in desk.programme_bookings_for_programme_session_id(value)]


@router.post("/programme-bookings/{programme_booking_id}/status")
def change_programme_booking_status(programme_booking_id: str, to: str) -> dict:
    """Move a programme booking to another status."""
    try:
        return asdict(desk.move_programme_booking(programme_booking_id, to))
    except ProgrammesRuleBroken as err:
        raise HTTPException(status_code=409, detail=str(err)) from err
    except ProgrammesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/session-feedback", status_code=201)
def create_session_feedback(body: dict) -> dict:
    """Add a session feedback from the fields in the request body."""
    try:
        session_feedback = desk.add_session_feedback(SessionFeedback(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (ProgrammesInputError, ProgrammesRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except ProgrammesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(session_feedback)


@router.get("/session-feedback/{session_feedback_id}")
def read_session_feedback(session_feedback_id: str) -> dict:
    """One session feedback by id."""
    try:
        return asdict(desk.find_session_feedback(session_feedback_id))
    except ProgrammesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/session-feedback")
def browse_session_feedback(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of session feedback."""
    return [asdict(x) for x in desk.list_session_feedback(min(limit, 500), max(offset, 0))]


@router.get("/session-feedback/by-programme-session-id/{value}")
def session_feedback_by_programme_session_id(value: str) -> list[dict]:
    """The session feedback that point at one programme session."""
    return [asdict(x) for x in desk.session_feedback_for_programme_session_id(value)]


@router.delete("/session-feedback/{session_feedback_id}", status_code=204)
def delete_session_feedback(session_feedback_id: str) -> None:
    """Delete a session feedback."""
    try:
        desk.remove_session_feedback(session_feedback_id)
    except ProgrammesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
