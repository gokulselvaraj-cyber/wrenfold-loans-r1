"""HTTP endpoints of digital lending, mounted under /digital by loans/app.py."""
from dataclasses import asdict

from fastapi import APIRouter, HTTPException

from loans.digital.desk import DigitalDesk
from loans.digital.errors import DigitalInputError, DigitalNotFound, DigitalRuleBroken
from loans.digital.models import DigitalLicence, DigitalLending, ReaderDevice, LicenceWaitlist, LicenceUsage

router = APIRouter()
desk = DigitalDesk()


@router.post("/digital-licences", status_code=201)
def create_digital_licence(body: dict) -> dict:
    """Add a digital licence from the fields in the request body."""
    try:
        digital_licence = desk.add_digital_licence(DigitalLicence(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (DigitalInputError, DigitalRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except DigitalNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(digital_licence)


@router.get("/digital-licences/{digital_licence_id}")
def read_digital_licence(digital_licence_id: str) -> dict:
    """One digital licence by id."""
    try:
        return asdict(desk.find_digital_licence(digital_licence_id))
    except DigitalNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/digital-licences")
def browse_digital_licences(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of digital licences."""
    return [asdict(x) for x in desk.list_digital_licences(min(limit, 500), max(offset, 0))]


@router.get("/digital-licences/by-edition-id/{value}")
def digital_licences_by_edition_id(value: str) -> list[dict]:
    """The digital licences that point at one edition."""
    return [asdict(x) for x in desk.digital_licences_for_edition_id(value)]


@router.get("/digital-licences/by-supplier-id/{value}")
def digital_licences_by_supplier_id(value: str) -> list[dict]:
    """The digital licences that point at one supplier."""
    return [asdict(x) for x in desk.digital_licences_for_supplier_id(value)]


@router.delete("/digital-licences/{digital_licence_id}", status_code=204)
def delete_digital_licence(digital_licence_id: str) -> None:
    """Delete a digital licence."""
    try:
        desk.remove_digital_licence(digital_licence_id)
    except DigitalNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/digital-lendings", status_code=201)
def create_digital_lending(body: dict) -> dict:
    """Add a digital lending from the fields in the request body."""
    try:
        digital_lending = desk.add_digital_lending(DigitalLending(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (DigitalInputError, DigitalRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except DigitalNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(digital_lending)


@router.get("/digital-lendings/{digital_lending_id}")
def read_digital_lending(digital_lending_id: str) -> dict:
    """One digital lending by id."""
    try:
        return asdict(desk.find_digital_lending(digital_lending_id))
    except DigitalNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/digital-lendings")
def browse_digital_lendings(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of digital lendings."""
    return [asdict(x) for x in desk.list_digital_lendings(min(limit, 500), max(offset, 0))]


@router.get("/digital-lendings/by-digital-licence-id/{value}")
def digital_lendings_by_digital_licence_id(value: str) -> list[dict]:
    """The digital lendings that point at one digital licence."""
    return [asdict(x) for x in desk.digital_lendings_for_digital_licence_id(value)]


@router.delete("/digital-lendings/{digital_lending_id}", status_code=204)
def delete_digital_lending(digital_lending_id: str) -> None:
    """Delete a digital lending."""
    try:
        desk.remove_digital_lending(digital_lending_id)
    except DigitalNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/reader-devices", status_code=201)
def create_reader_device(body: dict) -> dict:
    """Add a reader device from the fields in the request body."""
    try:
        reader_device = desk.add_reader_device(ReaderDevice(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (DigitalInputError, DigitalRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except DigitalNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(reader_device)


@router.get("/reader-devices/{reader_device_id}")
def read_reader_device(reader_device_id: str) -> dict:
    """One reader device by id."""
    try:
        return asdict(desk.find_reader_device(reader_device_id))
    except DigitalNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/reader-devices")
def browse_reader_devices(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of reader devices."""
    return [asdict(x) for x in desk.list_reader_devices(min(limit, 500), max(offset, 0))]


@router.delete("/reader-devices/{reader_device_id}", status_code=204)
def delete_reader_device(reader_device_id: str) -> None:
    """Delete a reader device."""
    try:
        desk.remove_reader_device(reader_device_id)
    except DigitalNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/licence-waitlists", status_code=201)
def create_licence_waitlist(body: dict) -> dict:
    """Add a licence waitlist from the fields in the request body."""
    try:
        licence_waitlist = desk.add_licence_waitlist(LicenceWaitlist(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (DigitalInputError, DigitalRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except DigitalNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(licence_waitlist)


@router.get("/licence-waitlists/{licence_waitlist_id}")
def read_licence_waitlist(licence_waitlist_id: str) -> dict:
    """One licence waitlist by id."""
    try:
        return asdict(desk.find_licence_waitlist(licence_waitlist_id))
    except DigitalNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/licence-waitlists")
def browse_licence_waitlists(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of licence waitlists."""
    return [asdict(x) for x in desk.list_licence_waitlists(min(limit, 500), max(offset, 0))]


@router.get("/licence-waitlists/by-digital-licence-id/{value}")
def licence_waitlists_by_digital_licence_id(value: str) -> list[dict]:
    """The licence waitlists that point at one digital licence."""
    return [asdict(x) for x in desk.licence_waitlists_for_digital_licence_id(value)]


@router.delete("/licence-waitlists/{licence_waitlist_id}", status_code=204)
def delete_licence_waitlist(licence_waitlist_id: str) -> None:
    """Delete a licence waitlist."""
    try:
        desk.remove_licence_waitlist(licence_waitlist_id)
    except DigitalNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/licence-usage", status_code=201)
def create_licence_usage(body: dict) -> dict:
    """Add a licence usage from the fields in the request body."""
    try:
        licence_usage = desk.add_licence_usage(LicenceUsage(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (DigitalInputError, DigitalRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except DigitalNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(licence_usage)


@router.get("/licence-usage/{licence_usage_id}")
def read_licence_usage(licence_usage_id: str) -> dict:
    """One licence usage by id."""
    try:
        return asdict(desk.find_licence_usage(licence_usage_id))
    except DigitalNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/licence-usage")
def browse_licence_usage(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of licence usage."""
    return [asdict(x) for x in desk.list_licence_usage(min(limit, 500), max(offset, 0))]


@router.get("/licence-usage/by-digital-licence-id/{value}")
def licence_usage_by_digital_licence_id(value: str) -> list[dict]:
    """The licence usage that point at one digital licence."""
    return [asdict(x) for x in desk.licence_usage_for_digital_licence_id(value)]


@router.delete("/licence-usage/{licence_usage_id}", status_code=204)
def delete_licence_usage(licence_usage_id: str) -> None:
    """Delete a licence usage."""
    try:
        desk.remove_licence_usage(licence_usage_id)
    except DigitalNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
