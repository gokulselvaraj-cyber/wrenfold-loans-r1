"""HTTP endpoints of stock rotation, mounted under /rotation by loans/app.py."""
from dataclasses import asdict

from fastapi import APIRouter, HTTPException

from loans.rotation.desk import RotationDesk
from loans.rotation.errors import RotationInputError, RotationNotFound, RotationRuleBroken
from loans.rotation.models import RotationPlan, RotationBatch, RotationLine, WeedingList, WeedingLine

router = APIRouter()
desk = RotationDesk()


@router.post("/rotation-plans", status_code=201)
def create_rotation_plan(body: dict) -> dict:
    """Add a rotation plan from the fields in the request body."""
    try:
        rotation_plan = desk.add_rotation_plan(RotationPlan(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (RotationInputError, RotationRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except RotationNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(rotation_plan)


@router.get("/rotation-plans/{rotation_plan_id}")
def read_rotation_plan(rotation_plan_id: str) -> dict:
    """One rotation plan by id."""
    try:
        return asdict(desk.find_rotation_plan(rotation_plan_id))
    except RotationNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/rotation-plans")
def browse_rotation_plans(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of rotation plans."""
    return [asdict(x) for x in desk.list_rotation_plans(min(limit, 500), max(offset, 0))]


@router.delete("/rotation-plans/{rotation_plan_id}", status_code=204)
def delete_rotation_plan(rotation_plan_id: str) -> None:
    """Delete a rotation plan."""
    try:
        desk.remove_rotation_plan(rotation_plan_id)
    except RotationNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/rotation-batches", status_code=201)
def create_rotation_batch(body: dict) -> dict:
    """Add a rotation batch from the fields in the request body."""
    try:
        rotation_batch = desk.add_rotation_batch(RotationBatch(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (RotationInputError, RotationRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except RotationNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(rotation_batch)


@router.get("/rotation-batches/{rotation_batch_id}")
def read_rotation_batch(rotation_batch_id: str) -> dict:
    """One rotation batch by id."""
    try:
        return asdict(desk.find_rotation_batch(rotation_batch_id))
    except RotationNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/rotation-batches")
def browse_rotation_batches(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of rotation batches."""
    return [asdict(x) for x in desk.list_rotation_batches(min(limit, 500), max(offset, 0))]


@router.get("/rotation-batches/by-rotation-plan-id/{value}")
def rotation_batches_by_rotation_plan_id(value: str) -> list[dict]:
    """The rotation batches that point at one rotation plan."""
    return [asdict(x) for x in desk.rotation_batches_for_rotation_plan_id(value)]


@router.get("/rotation-batches/by-from-branch-id/{value}")
def rotation_batches_by_from_branch_id(value: str) -> list[dict]:
    """The rotation batches that point at one branch."""
    return [asdict(x) for x in desk.rotation_batches_for_from_branch_id(value)]


@router.get("/rotation-batches/by-to-branch-id/{value}")
def rotation_batches_by_to_branch_id(value: str) -> list[dict]:
    """The rotation batches that point at one branch."""
    return [asdict(x) for x in desk.rotation_batches_for_to_branch_id(value)]


@router.post("/rotation-batches/{rotation_batch_id}/status")
def change_rotation_batch_status(rotation_batch_id: str, to: str) -> dict:
    """Move a rotation batch to another status."""
    try:
        return asdict(desk.move_rotation_batch(rotation_batch_id, to))
    except RotationRuleBroken as err:
        raise HTTPException(status_code=409, detail=str(err)) from err
    except RotationNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/rotation-lines", status_code=201)
def create_rotation_line(body: dict) -> dict:
    """Add a rotation line from the fields in the request body."""
    try:
        rotation_line = desk.add_rotation_line(RotationLine(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (RotationInputError, RotationRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except RotationNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(rotation_line)


@router.get("/rotation-lines/{rotation_line_id}")
def read_rotation_line(rotation_line_id: str) -> dict:
    """One rotation line by id."""
    try:
        return asdict(desk.find_rotation_line(rotation_line_id))
    except RotationNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/rotation-lines")
def browse_rotation_lines(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of rotation lines."""
    return [asdict(x) for x in desk.list_rotation_lines(min(limit, 500), max(offset, 0))]


@router.get("/rotation-lines/by-rotation-batch-id/{value}")
def rotation_lines_by_rotation_batch_id(value: str) -> list[dict]:
    """The rotation lines that point at one rotation batch."""
    return [asdict(x) for x in desk.rotation_lines_for_rotation_batch_id(value)]


@router.get("/rotation-lines/by-copy-id/{value}")
def rotation_lines_by_copy_id(value: str) -> list[dict]:
    """The rotation lines that point at one copy."""
    return [asdict(x) for x in desk.rotation_lines_for_copy_id(value)]


@router.delete("/rotation-lines/{rotation_line_id}", status_code=204)
def delete_rotation_line(rotation_line_id: str) -> None:
    """Delete a rotation line."""
    try:
        desk.remove_rotation_line(rotation_line_id)
    except RotationNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/weeding-lists", status_code=201)
def create_weeding_list(body: dict) -> dict:
    """Add a weeding list from the fields in the request body."""
    try:
        weeding_list = desk.add_weeding_list(WeedingList(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (RotationInputError, RotationRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except RotationNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(weeding_list)


@router.get("/weeding-lists/{weeding_list_id}")
def read_weeding_list(weeding_list_id: str) -> dict:
    """One weeding list by id."""
    try:
        return asdict(desk.find_weeding_list(weeding_list_id))
    except RotationNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/weeding-lists")
def browse_weeding_lists(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of weeding lists."""
    return [asdict(x) for x in desk.list_weeding_lists(min(limit, 500), max(offset, 0))]


@router.get("/weeding-lists/by-branch-id/{value}")
def weeding_lists_by_branch_id(value: str) -> list[dict]:
    """The weeding lists that point at one branch."""
    return [asdict(x) for x in desk.weeding_lists_for_branch_id(value)]


@router.post("/weeding-lists/{weeding_list_id}/status")
def change_weeding_list_status(weeding_list_id: str, to: str) -> dict:
    """Move a weeding list to another status."""
    try:
        return asdict(desk.move_weeding_list(weeding_list_id, to))
    except RotationRuleBroken as err:
        raise HTTPException(status_code=409, detail=str(err)) from err
    except RotationNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/weeding-lines", status_code=201)
def create_weeding_line(body: dict) -> dict:
    """Add a weeding line from the fields in the request body."""
    try:
        weeding_line = desk.add_weeding_line(WeedingLine(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (RotationInputError, RotationRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except RotationNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(weeding_line)


@router.get("/weeding-lines/{weeding_line_id}")
def read_weeding_line(weeding_line_id: str) -> dict:
    """One weeding line by id."""
    try:
        return asdict(desk.find_weeding_line(weeding_line_id))
    except RotationNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/weeding-lines")
def browse_weeding_lines(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of weeding lines."""
    return [asdict(x) for x in desk.list_weeding_lines(min(limit, 500), max(offset, 0))]


@router.get("/weeding-lines/by-weeding-list-id/{value}")
def weeding_lines_by_weeding_list_id(value: str) -> list[dict]:
    """The weeding lines that point at one weeding list."""
    return [asdict(x) for x in desk.weeding_lines_for_weeding_list_id(value)]


@router.get("/weeding-lines/by-copy-id/{value}")
def weeding_lines_by_copy_id(value: str) -> list[dict]:
    """The weeding lines that point at one copy."""
    return [asdict(x) for x in desk.weeding_lines_for_copy_id(value)]


@router.delete("/weeding-lines/{weeding_line_id}", status_code=204)
def delete_weeding_line(weeding_line_id: str) -> None:
    """Delete a weeding line."""
    try:
        desk.remove_weeding_line(weeding_line_id)
    except RotationNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
