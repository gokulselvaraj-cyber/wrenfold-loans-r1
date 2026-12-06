"""HTTP endpoints of home library service, mounted under /homeservice by loans/app.py."""
from dataclasses import asdict

from fastapi import APIRouter, HTTPException

from loans.homeservice.desk import HomeserviceDesk
from loans.homeservice.errors import HomeserviceInputError, HomeserviceNotFound, HomeserviceRuleBroken
from loans.homeservice.models import HomeRoute, HomeReaderProfile, HomeVisit, VisitItem, DriverShift

router = APIRouter()
desk = HomeserviceDesk()


@router.post("/home-routes", status_code=201)
def create_home_route(body: dict) -> dict:
    """Add a home route from the fields in the request body."""
    try:
        home_route = desk.add_home_route(HomeRoute(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (HomeserviceInputError, HomeserviceRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except HomeserviceNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(home_route)


@router.get("/home-routes/{home_route_id}")
def read_home_route(home_route_id: str) -> dict:
    """One home route by id."""
    try:
        return asdict(desk.find_home_route(home_route_id))
    except HomeserviceNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/home-routes")
def browse_home_routes(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of home routes."""
    return [asdict(x) for x in desk.list_home_routes(min(limit, 500), max(offset, 0))]


@router.delete("/home-routes/{home_route_id}", status_code=204)
def delete_home_route(home_route_id: str) -> None:
    """Delete a home route."""
    try:
        desk.remove_home_route(home_route_id)
    except HomeserviceNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/home-reader-profiles", status_code=201)
def create_home_reader_profile(body: dict) -> dict:
    """Add a home reader profile from the fields in the request body."""
    try:
        home_reader_profile = desk.add_home_reader_profile(HomeReaderProfile(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (HomeserviceInputError, HomeserviceRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except HomeserviceNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(home_reader_profile)


@router.get("/home-reader-profiles/{home_reader_profile_id}")
def read_home_reader_profile(home_reader_profile_id: str) -> dict:
    """One home reader profile by id."""
    try:
        return asdict(desk.find_home_reader_profile(home_reader_profile_id))
    except HomeserviceNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/home-reader-profiles")
def browse_home_reader_profiles(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of home reader profiles."""
    return [asdict(x) for x in desk.list_home_reader_profiles(min(limit, 500), max(offset, 0))]


@router.get("/home-reader-profiles/by-home-route-id/{value}")
def home_reader_profiles_by_home_route_id(value: str) -> list[dict]:
    """The home reader profiles that point at one home route."""
    return [asdict(x) for x in desk.home_reader_profiles_for_home_route_id(value)]


@router.delete("/home-reader-profiles/{home_reader_profile_id}", status_code=204)
def delete_home_reader_profile(home_reader_profile_id: str) -> None:
    """Delete a home reader profile."""
    try:
        desk.remove_home_reader_profile(home_reader_profile_id)
    except HomeserviceNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/home-visits", status_code=201)
def create_home_visit(body: dict) -> dict:
    """Add a home visit from the fields in the request body."""
    try:
        home_visit = desk.add_home_visit(HomeVisit(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (HomeserviceInputError, HomeserviceRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except HomeserviceNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(home_visit)


@router.get("/home-visits/{home_visit_id}")
def read_home_visit(home_visit_id: str) -> dict:
    """One home visit by id."""
    try:
        return asdict(desk.find_home_visit(home_visit_id))
    except HomeserviceNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/home-visits")
def browse_home_visits(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of home visits."""
    return [asdict(x) for x in desk.list_home_visits(min(limit, 500), max(offset, 0))]


@router.get("/home-visits/by-home-route-id/{value}")
def home_visits_by_home_route_id(value: str) -> list[dict]:
    """The home visits that point at one home route."""
    return [asdict(x) for x in desk.home_visits_for_home_route_id(value)]


@router.get("/home-visits/by-home-reader-profile-id/{value}")
def home_visits_by_home_reader_profile_id(value: str) -> list[dict]:
    """The home visits that point at one home reader profile."""
    return [asdict(x) for x in desk.home_visits_for_home_reader_profile_id(value)]


@router.post("/home-visits/{home_visit_id}/status")
def change_home_visit_status(home_visit_id: str, to: str) -> dict:
    """Move a home visit to another status."""
    try:
        return asdict(desk.move_home_visit(home_visit_id, to))
    except HomeserviceRuleBroken as err:
        raise HTTPException(status_code=409, detail=str(err)) from err
    except HomeserviceNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/visit-items", status_code=201)
def create_visit_item(body: dict) -> dict:
    """Add a visit item from the fields in the request body."""
    try:
        visit_item = desk.add_visit_item(VisitItem(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (HomeserviceInputError, HomeserviceRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except HomeserviceNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(visit_item)


@router.get("/visit-items/{visit_item_id}")
def read_visit_item(visit_item_id: str) -> dict:
    """One visit item by id."""
    try:
        return asdict(desk.find_visit_item(visit_item_id))
    except HomeserviceNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/visit-items")
def browse_visit_items(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of visit items."""
    return [asdict(x) for x in desk.list_visit_items(min(limit, 500), max(offset, 0))]


@router.get("/visit-items/by-home-visit-id/{value}")
def visit_items_by_home_visit_id(value: str) -> list[dict]:
    """The visit items that point at one home visit."""
    return [asdict(x) for x in desk.visit_items_for_home_visit_id(value)]


@router.get("/visit-items/by-copy-id/{value}")
def visit_items_by_copy_id(value: str) -> list[dict]:
    """The visit items that point at one copy."""
    return [asdict(x) for x in desk.visit_items_for_copy_id(value)]


@router.delete("/visit-items/{visit_item_id}", status_code=204)
def delete_visit_item(visit_item_id: str) -> None:
    """Delete a visit item."""
    try:
        desk.remove_visit_item(visit_item_id)
    except HomeserviceNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/driver-shifts", status_code=201)
def create_driver_shift(body: dict) -> dict:
    """Add a driver shift from the fields in the request body."""
    try:
        driver_shift = desk.add_driver_shift(DriverShift(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (HomeserviceInputError, HomeserviceRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except HomeserviceNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(driver_shift)


@router.get("/driver-shifts/{driver_shift_id}")
def read_driver_shift(driver_shift_id: str) -> dict:
    """One driver shift by id."""
    try:
        return asdict(desk.find_driver_shift(driver_shift_id))
    except HomeserviceNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/driver-shifts")
def browse_driver_shifts(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of driver shifts."""
    return [asdict(x) for x in desk.list_driver_shifts(min(limit, 500), max(offset, 0))]


@router.get("/driver-shifts/by-home-route-id/{value}")
def driver_shifts_by_home_route_id(value: str) -> list[dict]:
    """The driver shifts that point at one home route."""
    return [asdict(x) for x in desk.driver_shifts_for_home_route_id(value)]


@router.delete("/driver-shifts/{driver_shift_id}", status_code=204)
def delete_driver_shift(driver_shift_id: str) -> None:
    """Delete a driver shift."""
    try:
        desk.remove_driver_shift(driver_shift_id)
    except HomeserviceNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
