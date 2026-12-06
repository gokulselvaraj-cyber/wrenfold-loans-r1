"""HTTP endpoints of stocktake, mounted under /stocktake by loans/app.py."""
from dataclasses import asdict

from fastapi import APIRouter, HTTPException

from loans.stocktake.desk import StocktakeDesk
from loans.stocktake.errors import StocktakeInputError, StocktakeNotFound, StocktakeRuleBroken
from loans.stocktake.models import ShelfCount, ShelfCountLine, CountDiscrepancy, CopyWithdrawal, CopyRepair

router = APIRouter()
desk = StocktakeDesk()


@router.post("/shelf-counts", status_code=201)
def create_shelf_count(body: dict) -> dict:
    """Add a shelf count from the fields in the request body."""
    try:
        shelf_count = desk.add_shelf_count(ShelfCount(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (StocktakeInputError, StocktakeRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except StocktakeNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(shelf_count)


@router.get("/shelf-counts/{shelf_count_id}")
def read_shelf_count(shelf_count_id: str) -> dict:
    """One shelf count by id."""
    try:
        return asdict(desk.find_shelf_count(shelf_count_id))
    except StocktakeNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/shelf-counts")
def browse_shelf_counts(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of shelf counts."""
    return [asdict(x) for x in desk.list_shelf_counts(min(limit, 500), max(offset, 0))]


@router.get("/shelf-counts/by-branch-id/{value}")
def shelf_counts_by_branch_id(value: str) -> list[dict]:
    """The shelf counts that point at one branch."""
    return [asdict(x) for x in desk.shelf_counts_for_branch_id(value)]


@router.post("/shelf-counts/{shelf_count_id}/status")
def change_shelf_count_status(shelf_count_id: str, to: str) -> dict:
    """Move a shelf count to another status."""
    try:
        return asdict(desk.move_shelf_count(shelf_count_id, to))
    except StocktakeRuleBroken as err:
        raise HTTPException(status_code=409, detail=str(err)) from err
    except StocktakeNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/shelf-count-lines", status_code=201)
def create_shelf_count_line(body: dict) -> dict:
    """Add a shelf count line from the fields in the request body."""
    try:
        shelf_count_line = desk.add_shelf_count_line(ShelfCountLine(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (StocktakeInputError, StocktakeRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except StocktakeNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(shelf_count_line)


@router.get("/shelf-count-lines/{shelf_count_line_id}")
def read_shelf_count_line(shelf_count_line_id: str) -> dict:
    """One shelf count line by id."""
    try:
        return asdict(desk.find_shelf_count_line(shelf_count_line_id))
    except StocktakeNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/shelf-count-lines")
def browse_shelf_count_lines(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of shelf count lines."""
    return [asdict(x) for x in desk.list_shelf_count_lines(min(limit, 500), max(offset, 0))]


@router.get("/shelf-count-lines/by-shelf-count-id/{value}")
def shelf_count_lines_by_shelf_count_id(value: str) -> list[dict]:
    """The shelf count lines that point at one shelf count."""
    return [asdict(x) for x in desk.shelf_count_lines_for_shelf_count_id(value)]


@router.delete("/shelf-count-lines/{shelf_count_line_id}", status_code=204)
def delete_shelf_count_line(shelf_count_line_id: str) -> None:
    """Delete a shelf count line."""
    try:
        desk.remove_shelf_count_line(shelf_count_line_id)
    except StocktakeNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/count-discrepancies", status_code=201)
def create_count_discrepancy(body: dict) -> dict:
    """Add a count discrepancy from the fields in the request body."""
    try:
        count_discrepancy = desk.add_count_discrepancy(CountDiscrepancy(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (StocktakeInputError, StocktakeRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except StocktakeNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(count_discrepancy)


@router.get("/count-discrepancies/{count_discrepancy_id}")
def read_count_discrepancy(count_discrepancy_id: str) -> dict:
    """One count discrepancy by id."""
    try:
        return asdict(desk.find_count_discrepancy(count_discrepancy_id))
    except StocktakeNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/count-discrepancies")
def browse_count_discrepancies(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of count discrepancies."""
    return [asdict(x) for x in desk.list_count_discrepancies(min(limit, 500), max(offset, 0))]


@router.get("/count-discrepancies/by-shelf-count-id/{value}")
def count_discrepancies_by_shelf_count_id(value: str) -> list[dict]:
    """The count discrepancies that point at one shelf count."""
    return [asdict(x) for x in desk.count_discrepancies_for_shelf_count_id(value)]


@router.get("/count-discrepancies/by-copy-id/{value}")
def count_discrepancies_by_copy_id(value: str) -> list[dict]:
    """The count discrepancies that point at one copy."""
    return [asdict(x) for x in desk.count_discrepancies_for_copy_id(value)]


@router.delete("/count-discrepancies/{count_discrepancy_id}", status_code=204)
def delete_count_discrepancy(count_discrepancy_id: str) -> None:
    """Delete a count discrepancy."""
    try:
        desk.remove_count_discrepancy(count_discrepancy_id)
    except StocktakeNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/copy-withdrawals", status_code=201)
def create_copy_withdrawal(body: dict) -> dict:
    """Add a copy withdrawal from the fields in the request body."""
    try:
        copy_withdrawal = desk.add_copy_withdrawal(CopyWithdrawal(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (StocktakeInputError, StocktakeRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except StocktakeNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(copy_withdrawal)


@router.get("/copy-withdrawals/{copy_withdrawal_id}")
def read_copy_withdrawal(copy_withdrawal_id: str) -> dict:
    """One copy withdrawal by id."""
    try:
        return asdict(desk.find_copy_withdrawal(copy_withdrawal_id))
    except StocktakeNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/copy-withdrawals")
def browse_copy_withdrawals(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of copy withdrawals."""
    return [asdict(x) for x in desk.list_copy_withdrawals(min(limit, 500), max(offset, 0))]


@router.get("/copy-withdrawals/by-copy-id/{value}")
def copy_withdrawals_by_copy_id(value: str) -> list[dict]:
    """The copy withdrawals that point at one copy."""
    return [asdict(x) for x in desk.copy_withdrawals_for_copy_id(value)]


@router.delete("/copy-withdrawals/{copy_withdrawal_id}", status_code=204)
def delete_copy_withdrawal(copy_withdrawal_id: str) -> None:
    """Delete a copy withdrawal."""
    try:
        desk.remove_copy_withdrawal(copy_withdrawal_id)
    except StocktakeNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/copy-repairs", status_code=201)
def create_copy_repair(body: dict) -> dict:
    """Add a copy repair from the fields in the request body."""
    try:
        copy_repair = desk.add_copy_repair(CopyRepair(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (StocktakeInputError, StocktakeRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except StocktakeNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(copy_repair)


@router.get("/copy-repairs/{copy_repair_id}")
def read_copy_repair(copy_repair_id: str) -> dict:
    """One copy repair by id."""
    try:
        return asdict(desk.find_copy_repair(copy_repair_id))
    except StocktakeNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/copy-repairs")
def browse_copy_repairs(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of copy repairs."""
    return [asdict(x) for x in desk.list_copy_repairs(min(limit, 500), max(offset, 0))]


@router.get("/copy-repairs/by-copy-id/{value}")
def copy_repairs_by_copy_id(value: str) -> list[dict]:
    """The copy repairs that point at one copy."""
    return [asdict(x) for x in desk.copy_repairs_for_copy_id(value)]


@router.delete("/copy-repairs/{copy_repair_id}", status_code=204)
def delete_copy_repair(copy_repair_id: str) -> None:
    """Delete a copy repair."""
    try:
        desk.remove_copy_repair(copy_repair_id)
    except StocktakeNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
