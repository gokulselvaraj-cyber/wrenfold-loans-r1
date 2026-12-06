"""HTTP endpoints of public computers, mounted under /publicpc by loans/app.py."""
from dataclasses import asdict

from fastapi import APIRouter, HTTPException

from loans.publicpc.desk import PublicpcDesk
from loans.publicpc.errors import PublicpcInputError, PublicpcNotFound, PublicpcRuleBroken
from loans.publicpc.models import PublicComputer, ComputerBooking, PrintPriceBand, PrintJob, PrintAllowance

router = APIRouter()
desk = PublicpcDesk()


@router.post("/public-computers", status_code=201)
def create_public_computer(body: dict) -> dict:
    """Add a public computer from the fields in the request body."""
    try:
        public_computer = desk.add_public_computer(PublicComputer(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (PublicpcInputError, PublicpcRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except PublicpcNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(public_computer)


@router.get("/public-computers/{public_computer_id}")
def read_public_computer(public_computer_id: str) -> dict:
    """One public computer by id."""
    try:
        return asdict(desk.find_public_computer(public_computer_id))
    except PublicpcNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/public-computers")
def browse_public_computers(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of public computers."""
    return [asdict(x) for x in desk.list_public_computers(min(limit, 500), max(offset, 0))]


@router.get("/public-computers/by-branch-id/{value}")
def public_computers_by_branch_id(value: str) -> list[dict]:
    """The public computers that point at one branch."""
    return [asdict(x) for x in desk.public_computers_for_branch_id(value)]


@router.delete("/public-computers/{public_computer_id}", status_code=204)
def delete_public_computer(public_computer_id: str) -> None:
    """Delete a public computer."""
    try:
        desk.remove_public_computer(public_computer_id)
    except PublicpcNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/computer-bookings", status_code=201)
def create_computer_booking(body: dict) -> dict:
    """Add a computer booking from the fields in the request body."""
    try:
        computer_booking = desk.add_computer_booking(ComputerBooking(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (PublicpcInputError, PublicpcRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except PublicpcNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(computer_booking)


@router.get("/computer-bookings/{computer_booking_id}")
def read_computer_booking(computer_booking_id: str) -> dict:
    """One computer booking by id."""
    try:
        return asdict(desk.find_computer_booking(computer_booking_id))
    except PublicpcNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/computer-bookings")
def browse_computer_bookings(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of computer bookings."""
    return [asdict(x) for x in desk.list_computer_bookings(min(limit, 500), max(offset, 0))]


@router.get("/computer-bookings/by-public-computer-id/{value}")
def computer_bookings_by_public_computer_id(value: str) -> list[dict]:
    """The computer bookings that point at one public computer."""
    return [asdict(x) for x in desk.computer_bookings_for_public_computer_id(value)]


@router.delete("/computer-bookings/{computer_booking_id}", status_code=204)
def delete_computer_booking(computer_booking_id: str) -> None:
    """Delete a computer booking."""
    try:
        desk.remove_computer_booking(computer_booking_id)
    except PublicpcNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/print-price-bands", status_code=201)
def create_print_price_band(body: dict) -> dict:
    """Add a print price band from the fields in the request body."""
    try:
        print_price_band = desk.add_print_price_band(PrintPriceBand(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (PublicpcInputError, PublicpcRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except PublicpcNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(print_price_band)


@router.get("/print-price-bands/{print_price_band_id}")
def read_print_price_band(print_price_band_id: str) -> dict:
    """One print price band by id."""
    try:
        return asdict(desk.find_print_price_band(print_price_band_id))
    except PublicpcNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/print-price-bands")
def browse_print_price_bands(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of print price bands."""
    return [asdict(x) for x in desk.list_print_price_bands(min(limit, 500), max(offset, 0))]


@router.delete("/print-price-bands/{print_price_band_id}", status_code=204)
def delete_print_price_band(print_price_band_id: str) -> None:
    """Delete a print price band."""
    try:
        desk.remove_print_price_band(print_price_band_id)
    except PublicpcNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/print-jobs", status_code=201)
def create_print_job(body: dict) -> dict:
    """Add a print job from the fields in the request body."""
    try:
        print_job = desk.add_print_job(PrintJob(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (PublicpcInputError, PublicpcRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except PublicpcNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(print_job)


@router.get("/print-jobs/{print_job_id}")
def read_print_job(print_job_id: str) -> dict:
    """One print job by id."""
    try:
        return asdict(desk.find_print_job(print_job_id))
    except PublicpcNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/print-jobs")
def browse_print_jobs(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of print jobs."""
    return [asdict(x) for x in desk.list_print_jobs(min(limit, 500), max(offset, 0))]


@router.get("/print-jobs/by-public-computer-id/{value}")
def print_jobs_by_public_computer_id(value: str) -> list[dict]:
    """The print jobs that point at one public computer."""
    return [asdict(x) for x in desk.print_jobs_for_public_computer_id(value)]


@router.get("/print-jobs/by-print-price-band-id/{value}")
def print_jobs_by_print_price_band_id(value: str) -> list[dict]:
    """The print jobs that point at one print price band."""
    return [asdict(x) for x in desk.print_jobs_for_print_price_band_id(value)]


@router.delete("/print-jobs/{print_job_id}", status_code=204)
def delete_print_job(print_job_id: str) -> None:
    """Delete a print job."""
    try:
        desk.remove_print_job(print_job_id)
    except PublicpcNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/print-allowances", status_code=201)
def create_print_allowance(body: dict) -> dict:
    """Add a print allowance from the fields in the request body."""
    try:
        print_allowance = desk.add_print_allowance(PrintAllowance(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (PublicpcInputError, PublicpcRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except PublicpcNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(print_allowance)


@router.get("/print-allowances/{print_allowance_id}")
def read_print_allowance(print_allowance_id: str) -> dict:
    """One print allowance by id."""
    try:
        return asdict(desk.find_print_allowance(print_allowance_id))
    except PublicpcNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/print-allowances")
def browse_print_allowances(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of print allowances."""
    return [asdict(x) for x in desk.list_print_allowances(min(limit, 500), max(offset, 0))]


@router.delete("/print-allowances/{print_allowance_id}", status_code=204)
def delete_print_allowance(print_allowance_id: str) -> None:
    """Delete a print allowance."""
    try:
        desk.remove_print_allowance(print_allowance_id)
    except PublicpcNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
