"""HTTP endpoints of inter-library lending, mounted under /interlending by loans/app.py."""
from dataclasses import asdict

from fastapi import APIRouter, HTTPException

from loans.interlending.desk import InterlendingDesk
from loans.interlending.errors import InterlendingInputError, InterlendingNotFound, InterlendingRuleBroken
from loans.interlending.models import PartnerLibrary, LendingRequest, OutboundParcel, InboundParcel, PartnerInvoice

router = APIRouter()
desk = InterlendingDesk()


@router.post("/partner-libraries", status_code=201)
def create_partner_library(body: dict) -> dict:
    """Add a partner library from the fields in the request body."""
    try:
        partner_library = desk.add_partner_library(PartnerLibrary(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (InterlendingInputError, InterlendingRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except InterlendingNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(partner_library)


@router.get("/partner-libraries/{partner_library_id}")
def read_partner_library(partner_library_id: str) -> dict:
    """One partner library by id."""
    try:
        return asdict(desk.find_partner_library(partner_library_id))
    except InterlendingNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/partner-libraries")
def browse_partner_libraries(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of partner libraries."""
    return [asdict(x) for x in desk.list_partner_libraries(min(limit, 500), max(offset, 0))]


@router.delete("/partner-libraries/{partner_library_id}", status_code=204)
def delete_partner_library(partner_library_id: str) -> None:
    """Delete a partner library."""
    try:
        desk.remove_partner_library(partner_library_id)
    except InterlendingNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/lending-requests", status_code=201)
def create_lending_request(body: dict) -> dict:
    """Add a lending request from the fields in the request body."""
    try:
        lending_request = desk.add_lending_request(LendingRequest(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (InterlendingInputError, InterlendingRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except InterlendingNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(lending_request)


@router.get("/lending-requests/{lending_request_id}")
def read_lending_request(lending_request_id: str) -> dict:
    """One lending request by id."""
    try:
        return asdict(desk.find_lending_request(lending_request_id))
    except InterlendingNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/lending-requests")
def browse_lending_requests(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of lending requests."""
    return [asdict(x) for x in desk.list_lending_requests(min(limit, 500), max(offset, 0))]


@router.get("/lending-requests/by-partner-library-id/{value}")
def lending_requests_by_partner_library_id(value: str) -> list[dict]:
    """The lending requests that point at one partner library."""
    return [asdict(x) for x in desk.lending_requests_for_partner_library_id(value)]


@router.get("/lending-requests/by-edition-id/{value}")
def lending_requests_by_edition_id(value: str) -> list[dict]:
    """The lending requests that point at one edition."""
    return [asdict(x) for x in desk.lending_requests_for_edition_id(value)]


@router.post("/lending-requests/{lending_request_id}/status")
def change_lending_request_status(lending_request_id: str, to: str) -> dict:
    """Move a lending request to another status."""
    try:
        return asdict(desk.move_lending_request(lending_request_id, to))
    except InterlendingRuleBroken as err:
        raise HTTPException(status_code=409, detail=str(err)) from err
    except InterlendingNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/outbound-parcels", status_code=201)
def create_outbound_parcel(body: dict) -> dict:
    """Add a outbound parcel from the fields in the request body."""
    try:
        outbound_parcel = desk.add_outbound_parcel(OutboundParcel(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (InterlendingInputError, InterlendingRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except InterlendingNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(outbound_parcel)


@router.get("/outbound-parcels/{outbound_parcel_id}")
def read_outbound_parcel(outbound_parcel_id: str) -> dict:
    """One outbound parcel by id."""
    try:
        return asdict(desk.find_outbound_parcel(outbound_parcel_id))
    except InterlendingNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/outbound-parcels")
def browse_outbound_parcels(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of outbound parcels."""
    return [asdict(x) for x in desk.list_outbound_parcels(min(limit, 500), max(offset, 0))]


@router.get("/outbound-parcels/by-lending-request-id/{value}")
def outbound_parcels_by_lending_request_id(value: str) -> list[dict]:
    """The outbound parcels that point at one lending request."""
    return [asdict(x) for x in desk.outbound_parcels_for_lending_request_id(value)]


@router.delete("/outbound-parcels/{outbound_parcel_id}", status_code=204)
def delete_outbound_parcel(outbound_parcel_id: str) -> None:
    """Delete a outbound parcel."""
    try:
        desk.remove_outbound_parcel(outbound_parcel_id)
    except InterlendingNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/inbound-parcels", status_code=201)
def create_inbound_parcel(body: dict) -> dict:
    """Add a inbound parcel from the fields in the request body."""
    try:
        inbound_parcel = desk.add_inbound_parcel(InboundParcel(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (InterlendingInputError, InterlendingRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except InterlendingNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(inbound_parcel)


@router.get("/inbound-parcels/{inbound_parcel_id}")
def read_inbound_parcel(inbound_parcel_id: str) -> dict:
    """One inbound parcel by id."""
    try:
        return asdict(desk.find_inbound_parcel(inbound_parcel_id))
    except InterlendingNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/inbound-parcels")
def browse_inbound_parcels(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of inbound parcels."""
    return [asdict(x) for x in desk.list_inbound_parcels(min(limit, 500), max(offset, 0))]


@router.get("/inbound-parcels/by-lending-request-id/{value}")
def inbound_parcels_by_lending_request_id(value: str) -> list[dict]:
    """The inbound parcels that point at one lending request."""
    return [asdict(x) for x in desk.inbound_parcels_for_lending_request_id(value)]


@router.delete("/inbound-parcels/{inbound_parcel_id}", status_code=204)
def delete_inbound_parcel(inbound_parcel_id: str) -> None:
    """Delete a inbound parcel."""
    try:
        desk.remove_inbound_parcel(inbound_parcel_id)
    except InterlendingNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/partner-invoices", status_code=201)
def create_partner_invoice(body: dict) -> dict:
    """Add a partner invoice from the fields in the request body."""
    try:
        partner_invoice = desk.add_partner_invoice(PartnerInvoice(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (InterlendingInputError, InterlendingRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except InterlendingNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(partner_invoice)


@router.get("/partner-invoices/{partner_invoice_id}")
def read_partner_invoice(partner_invoice_id: str) -> dict:
    """One partner invoice by id."""
    try:
        return asdict(desk.find_partner_invoice(partner_invoice_id))
    except InterlendingNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/partner-invoices")
def browse_partner_invoices(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of partner invoices."""
    return [asdict(x) for x in desk.list_partner_invoices(min(limit, 500), max(offset, 0))]


@router.get("/partner-invoices/by-partner-library-id/{value}")
def partner_invoices_by_partner_library_id(value: str) -> list[dict]:
    """The partner invoices that point at one partner library."""
    return [asdict(x) for x in desk.partner_invoices_for_partner_library_id(value)]


@router.delete("/partner-invoices/{partner_invoice_id}", status_code=204)
def delete_partner_invoice(partner_invoice_id: str) -> None:
    """Delete a partner invoice."""
    try:
        desk.remove_partner_invoice(partner_invoice_id)
    except InterlendingNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
