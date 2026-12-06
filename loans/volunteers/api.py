"""HTTP endpoints of volunteers, mounted under /volunteers by loans/app.py."""
from dataclasses import asdict

from fastapi import APIRouter, HTTPException

from loans.volunteers.desk import VolunteersDesk
from loans.volunteers.errors import VolunteersInputError, VolunteersNotFound, VolunteersRuleBroken
from loans.volunteers.models import VolunteerRole, VolunteerShift, ShiftSignup, TrainingModule, TrainingRecord

router = APIRouter()
desk = VolunteersDesk()


@router.post("/volunteer-roles", status_code=201)
def create_volunteer_role(body: dict) -> dict:
    """Add a volunteer role from the fields in the request body."""
    try:
        volunteer_role = desk.add_volunteer_role(VolunteerRole(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (VolunteersInputError, VolunteersRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except VolunteersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(volunteer_role)


@router.get("/volunteer-roles/{volunteer_role_id}")
def read_volunteer_role(volunteer_role_id: str) -> dict:
    """One volunteer role by id."""
    try:
        return asdict(desk.find_volunteer_role(volunteer_role_id))
    except VolunteersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/volunteer-roles")
def browse_volunteer_roles(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of volunteer roles."""
    return [asdict(x) for x in desk.list_volunteer_roles(min(limit, 500), max(offset, 0))]


@router.delete("/volunteer-roles/{volunteer_role_id}", status_code=204)
def delete_volunteer_role(volunteer_role_id: str) -> None:
    """Delete a volunteer role."""
    try:
        desk.remove_volunteer_role(volunteer_role_id)
    except VolunteersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/volunteer-shifts", status_code=201)
def create_volunteer_shift(body: dict) -> dict:
    """Add a volunteer shift from the fields in the request body."""
    try:
        volunteer_shift = desk.add_volunteer_shift(VolunteerShift(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (VolunteersInputError, VolunteersRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except VolunteersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(volunteer_shift)


@router.get("/volunteer-shifts/{volunteer_shift_id}")
def read_volunteer_shift(volunteer_shift_id: str) -> dict:
    """One volunteer shift by id."""
    try:
        return asdict(desk.find_volunteer_shift(volunteer_shift_id))
    except VolunteersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/volunteer-shifts")
def browse_volunteer_shifts(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of volunteer shifts."""
    return [asdict(x) for x in desk.list_volunteer_shifts(min(limit, 500), max(offset, 0))]


@router.get("/volunteer-shifts/by-volunteer-role-id/{value}")
def volunteer_shifts_by_volunteer_role_id(value: str) -> list[dict]:
    """The volunteer shifts that point at one volunteer role."""
    return [asdict(x) for x in desk.volunteer_shifts_for_volunteer_role_id(value)]


@router.get("/volunteer-shifts/by-branch-id/{value}")
def volunteer_shifts_by_branch_id(value: str) -> list[dict]:
    """The volunteer shifts that point at one branch."""
    return [asdict(x) for x in desk.volunteer_shifts_for_branch_id(value)]


@router.delete("/volunteer-shifts/{volunteer_shift_id}", status_code=204)
def delete_volunteer_shift(volunteer_shift_id: str) -> None:
    """Delete a volunteer shift."""
    try:
        desk.remove_volunteer_shift(volunteer_shift_id)
    except VolunteersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/shift-signups", status_code=201)
def create_shift_signup(body: dict) -> dict:
    """Add a shift signup from the fields in the request body."""
    try:
        shift_signup = desk.add_shift_signup(ShiftSignup(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (VolunteersInputError, VolunteersRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except VolunteersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(shift_signup)


@router.get("/shift-signups/{shift_signup_id}")
def read_shift_signup(shift_signup_id: str) -> dict:
    """One shift signup by id."""
    try:
        return asdict(desk.find_shift_signup(shift_signup_id))
    except VolunteersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/shift-signups")
def browse_shift_signups(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of shift signups."""
    return [asdict(x) for x in desk.list_shift_signups(min(limit, 500), max(offset, 0))]


@router.get("/shift-signups/by-volunteer-shift-id/{value}")
def shift_signups_by_volunteer_shift_id(value: str) -> list[dict]:
    """The shift signups that point at one volunteer shift."""
    return [asdict(x) for x in desk.shift_signups_for_volunteer_shift_id(value)]


@router.delete("/shift-signups/{shift_signup_id}", status_code=204)
def delete_shift_signup(shift_signup_id: str) -> None:
    """Delete a shift signup."""
    try:
        desk.remove_shift_signup(shift_signup_id)
    except VolunteersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/training-modules", status_code=201)
def create_training_module(body: dict) -> dict:
    """Add a training module from the fields in the request body."""
    try:
        training_module = desk.add_training_module(TrainingModule(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (VolunteersInputError, VolunteersRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except VolunteersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(training_module)


@router.get("/training-modules/{training_module_id}")
def read_training_module(training_module_id: str) -> dict:
    """One training module by id."""
    try:
        return asdict(desk.find_training_module(training_module_id))
    except VolunteersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/training-modules")
def browse_training_modules(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of training modules."""
    return [asdict(x) for x in desk.list_training_modules(min(limit, 500), max(offset, 0))]


@router.delete("/training-modules/{training_module_id}", status_code=204)
def delete_training_module(training_module_id: str) -> None:
    """Delete a training module."""
    try:
        desk.remove_training_module(training_module_id)
    except VolunteersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/training-records", status_code=201)
def create_training_record(body: dict) -> dict:
    """Add a training record from the fields in the request body."""
    try:
        training_record = desk.add_training_record(TrainingRecord(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (VolunteersInputError, VolunteersRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except VolunteersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(training_record)


@router.get("/training-records/{training_record_id}")
def read_training_record(training_record_id: str) -> dict:
    """One training record by id."""
    try:
        return asdict(desk.find_training_record(training_record_id))
    except VolunteersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/training-records")
def browse_training_records(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of training records."""
    return [asdict(x) for x in desk.list_training_records(min(limit, 500), max(offset, 0))]


@router.get("/training-records/by-training-module-id/{value}")
def training_records_by_training_module_id(value: str) -> list[dict]:
    """The training records that point at one training module."""
    return [asdict(x) for x in desk.training_records_for_training_module_id(value)]


@router.delete("/training-records/{training_record_id}", status_code=204)
def delete_training_record(training_record_id: str) -> None:
    """Delete a training record."""
    try:
        desk.remove_training_record(training_record_id)
    except VolunteersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
