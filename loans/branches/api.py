"""HTTP endpoints of branches, mounted under /branches by loans/app.py."""
from dataclasses import asdict

from fastapi import APIRouter, HTTPException

from loans.branches.desk import BranchesDesk
from loans.branches.errors import BranchesInputError, BranchesNotFound, BranchesRuleBroken
from loans.branches.models import Branch, OpeningSession, Closure, ServiceCounter, MobileStop

router = APIRouter()
desk = BranchesDesk()


@router.post("/branches", status_code=201)
def create_branch(body: dict) -> dict:
    """Add a branch from the fields in the request body."""
    try:
        branch = desk.add_branch(Branch(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (BranchesInputError, BranchesRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except BranchesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(branch)


@router.get("/branches/{branch_id}")
def read_branch(branch_id: str) -> dict:
    """One branch by id."""
    try:
        return asdict(desk.find_branch(branch_id))
    except BranchesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/branches")
def browse_branches(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of branches."""
    return [asdict(x) for x in desk.list_branches(min(limit, 500), max(offset, 0))]


@router.delete("/branches/{branch_id}", status_code=204)
def delete_branch(branch_id: str) -> None:
    """Delete a branch."""
    try:
        desk.remove_branch(branch_id)
    except BranchesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/opening-sessions", status_code=201)
def create_opening_session(body: dict) -> dict:
    """Add a opening session from the fields in the request body."""
    try:
        opening_session = desk.add_opening_session(OpeningSession(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (BranchesInputError, BranchesRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except BranchesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(opening_session)


@router.get("/opening-sessions/{opening_session_id}")
def read_opening_session(opening_session_id: str) -> dict:
    """One opening session by id."""
    try:
        return asdict(desk.find_opening_session(opening_session_id))
    except BranchesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/opening-sessions")
def browse_opening_sessions(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of opening sessions."""
    return [asdict(x) for x in desk.list_opening_sessions(min(limit, 500), max(offset, 0))]


@router.get("/opening-sessions/by-branch-id/{value}")
def opening_sessions_by_branch_id(value: str) -> list[dict]:
    """The opening sessions that point at one branch."""
    return [asdict(x) for x in desk.opening_sessions_for_branch_id(value)]


@router.delete("/opening-sessions/{opening_session_id}", status_code=204)
def delete_opening_session(opening_session_id: str) -> None:
    """Delete a opening session."""
    try:
        desk.remove_opening_session(opening_session_id)
    except BranchesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/closures", status_code=201)
def create_closure(body: dict) -> dict:
    """Add a closure from the fields in the request body."""
    try:
        closure = desk.add_closure(Closure(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (BranchesInputError, BranchesRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except BranchesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(closure)


@router.get("/closures/{closure_id}")
def read_closure(closure_id: str) -> dict:
    """One closure by id."""
    try:
        return asdict(desk.find_closure(closure_id))
    except BranchesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/closures")
def browse_closures(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of closures."""
    return [asdict(x) for x in desk.list_closures(min(limit, 500), max(offset, 0))]


@router.get("/closures/by-branch-id/{value}")
def closures_by_branch_id(value: str) -> list[dict]:
    """The closures that point at one branch."""
    return [asdict(x) for x in desk.closures_for_branch_id(value)]


@router.delete("/closures/{closure_id}", status_code=204)
def delete_closure(closure_id: str) -> None:
    """Delete a closure."""
    try:
        desk.remove_closure(closure_id)
    except BranchesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/service-counters", status_code=201)
def create_service_counter(body: dict) -> dict:
    """Add a service counter from the fields in the request body."""
    try:
        service_counter = desk.add_service_counter(ServiceCounter(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (BranchesInputError, BranchesRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except BranchesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(service_counter)


@router.get("/service-counters/{service_counter_id}")
def read_service_counter(service_counter_id: str) -> dict:
    """One service counter by id."""
    try:
        return asdict(desk.find_service_counter(service_counter_id))
    except BranchesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/service-counters")
def browse_service_counters(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of service counters."""
    return [asdict(x) for x in desk.list_service_counters(min(limit, 500), max(offset, 0))]


@router.get("/service-counters/by-branch-id/{value}")
def service_counters_by_branch_id(value: str) -> list[dict]:
    """The service counters that point at one branch."""
    return [asdict(x) for x in desk.service_counters_for_branch_id(value)]


@router.delete("/service-counters/{service_counter_id}", status_code=204)
def delete_service_counter(service_counter_id: str) -> None:
    """Delete a service counter."""
    try:
        desk.remove_service_counter(service_counter_id)
    except BranchesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/mobile-stops", status_code=201)
def create_mobile_stop(body: dict) -> dict:
    """Add a mobile stop from the fields in the request body."""
    try:
        mobile_stop = desk.add_mobile_stop(MobileStop(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (BranchesInputError, BranchesRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except BranchesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(mobile_stop)


@router.get("/mobile-stops/{mobile_stop_id}")
def read_mobile_stop(mobile_stop_id: str) -> dict:
    """One mobile stop by id."""
    try:
        return asdict(desk.find_mobile_stop(mobile_stop_id))
    except BranchesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/mobile-stops")
def browse_mobile_stops(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of mobile stops."""
    return [asdict(x) for x in desk.list_mobile_stops(min(limit, 500), max(offset, 0))]


@router.delete("/mobile-stops/{mobile_stop_id}", status_code=204)
def delete_mobile_stop(mobile_stop_id: str) -> None:
    """Delete a mobile stop."""
    try:
        desk.remove_mobile_stop(mobile_stop_id)
    except BranchesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
