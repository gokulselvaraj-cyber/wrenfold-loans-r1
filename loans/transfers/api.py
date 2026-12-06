"""HTTP endpoints of transfers, mounted under /transfers by loans/app.py."""
from dataclasses import asdict

from fastapi import APIRouter, HTTPException

from loans.transfers.desk import TransfersDesk
from loans.transfers.errors import TransfersInputError, TransfersNotFound, TransfersRuleBroken
from loans.transfers.models import VanRun, TransferRequest, Crate, CrateLine, CrateReceipt

router = APIRouter()
desk = TransfersDesk()


@router.post("/van-runs", status_code=201)
def create_van_run(body: dict) -> dict:
    """Add a van run from the fields in the request body."""
    try:
        van_run = desk.add_van_run(VanRun(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (TransfersInputError, TransfersRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except TransfersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(van_run)


@router.get("/van-runs/{van_run_id}")
def read_van_run(van_run_id: str) -> dict:
    """One van run by id."""
    try:
        return asdict(desk.find_van_run(van_run_id))
    except TransfersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/van-runs")
def browse_van_runs(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of van runs."""
    return [asdict(x) for x in desk.list_van_runs(min(limit, 500), max(offset, 0))]


@router.delete("/van-runs/{van_run_id}", status_code=204)
def delete_van_run(van_run_id: str) -> None:
    """Delete a van run."""
    try:
        desk.remove_van_run(van_run_id)
    except TransfersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/transfer-requests", status_code=201)
def create_transfer_request(body: dict) -> dict:
    """Add a transfer request from the fields in the request body."""
    try:
        transfer_request = desk.add_transfer_request(TransferRequest(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (TransfersInputError, TransfersRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except TransfersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(transfer_request)


@router.get("/transfer-requests/{transfer_request_id}")
def read_transfer_request(transfer_request_id: str) -> dict:
    """One transfer request by id."""
    try:
        return asdict(desk.find_transfer_request(transfer_request_id))
    except TransfersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/transfer-requests")
def browse_transfer_requests(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of transfer requests."""
    return [asdict(x) for x in desk.list_transfer_requests(min(limit, 500), max(offset, 0))]


@router.get("/transfer-requests/by-copy-id/{value}")
def transfer_requests_by_copy_id(value: str) -> list[dict]:
    """The transfer requests that point at one copy."""
    return [asdict(x) for x in desk.transfer_requests_for_copy_id(value)]


@router.get("/transfer-requests/by-from-branch-id/{value}")
def transfer_requests_by_from_branch_id(value: str) -> list[dict]:
    """The transfer requests that point at one branch."""
    return [asdict(x) for x in desk.transfer_requests_for_from_branch_id(value)]


@router.get("/transfer-requests/by-to-branch-id/{value}")
def transfer_requests_by_to_branch_id(value: str) -> list[dict]:
    """The transfer requests that point at one branch."""
    return [asdict(x) for x in desk.transfer_requests_for_to_branch_id(value)]


@router.post("/transfer-requests/{transfer_request_id}/status")
def change_transfer_request_status(transfer_request_id: str, to: str) -> dict:
    """Move a transfer request to another status."""
    try:
        return asdict(desk.move_transfer_request(transfer_request_id, to))
    except TransfersRuleBroken as err:
        raise HTTPException(status_code=409, detail=str(err)) from err
    except TransfersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/crates", status_code=201)
def create_crate(body: dict) -> dict:
    """Add a crate from the fields in the request body."""
    try:
        crate = desk.add_crate(Crate(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (TransfersInputError, TransfersRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except TransfersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(crate)


@router.get("/crates/{crate_id}")
def read_crate(crate_id: str) -> dict:
    """One crate by id."""
    try:
        return asdict(desk.find_crate(crate_id))
    except TransfersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/crates")
def browse_crates(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of crates."""
    return [asdict(x) for x in desk.list_crates(min(limit, 500), max(offset, 0))]


@router.get("/crates/by-van-run-id/{value}")
def crates_by_van_run_id(value: str) -> list[dict]:
    """The crates that point at one van run."""
    return [asdict(x) for x in desk.crates_for_van_run_id(value)]


@router.get("/crates/by-from-branch-id/{value}")
def crates_by_from_branch_id(value: str) -> list[dict]:
    """The crates that point at one branch."""
    return [asdict(x) for x in desk.crates_for_from_branch_id(value)]


@router.get("/crates/by-to-branch-id/{value}")
def crates_by_to_branch_id(value: str) -> list[dict]:
    """The crates that point at one branch."""
    return [asdict(x) for x in desk.crates_for_to_branch_id(value)]


@router.delete("/crates/{crate_id}", status_code=204)
def delete_crate(crate_id: str) -> None:
    """Delete a crate."""
    try:
        desk.remove_crate(crate_id)
    except TransfersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/crate-lines", status_code=201)
def create_crate_line(body: dict) -> dict:
    """Add a crate line from the fields in the request body."""
    try:
        crate_line = desk.add_crate_line(CrateLine(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (TransfersInputError, TransfersRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except TransfersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(crate_line)


@router.get("/crate-lines/{crate_line_id}")
def read_crate_line(crate_line_id: str) -> dict:
    """One crate line by id."""
    try:
        return asdict(desk.find_crate_line(crate_line_id))
    except TransfersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/crate-lines")
def browse_crate_lines(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of crate lines."""
    return [asdict(x) for x in desk.list_crate_lines(min(limit, 500), max(offset, 0))]


@router.get("/crate-lines/by-crate-id/{value}")
def crate_lines_by_crate_id(value: str) -> list[dict]:
    """The crate lines that point at one crate."""
    return [asdict(x) for x in desk.crate_lines_for_crate_id(value)]


@router.get("/crate-lines/by-transfer-request-id/{value}")
def crate_lines_by_transfer_request_id(value: str) -> list[dict]:
    """The crate lines that point at one transfer request."""
    return [asdict(x) for x in desk.crate_lines_for_transfer_request_id(value)]


@router.delete("/crate-lines/{crate_line_id}", status_code=204)
def delete_crate_line(crate_line_id: str) -> None:
    """Delete a crate line."""
    try:
        desk.remove_crate_line(crate_line_id)
    except TransfersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/crate-receipts", status_code=201)
def create_crate_receipt(body: dict) -> dict:
    """Add a crate receipt from the fields in the request body."""
    try:
        crate_receipt = desk.add_crate_receipt(CrateReceipt(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (TransfersInputError, TransfersRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except TransfersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(crate_receipt)


@router.get("/crate-receipts/{crate_receipt_id}")
def read_crate_receipt(crate_receipt_id: str) -> dict:
    """One crate receipt by id."""
    try:
        return asdict(desk.find_crate_receipt(crate_receipt_id))
    except TransfersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/crate-receipts")
def browse_crate_receipts(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of crate receipts."""
    return [asdict(x) for x in desk.list_crate_receipts(min(limit, 500), max(offset, 0))]


@router.get("/crate-receipts/by-crate-id/{value}")
def crate_receipts_by_crate_id(value: str) -> list[dict]:
    """The crate receipts that point at one crate."""
    return [asdict(x) for x in desk.crate_receipts_for_crate_id(value)]


@router.delete("/crate-receipts/{crate_receipt_id}", status_code=204)
def delete_crate_receipt(crate_receipt_id: str) -> None:
    """Delete a crate receipt."""
    try:
        desk.remove_crate_receipt(crate_receipt_id)
    except TransfersNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
