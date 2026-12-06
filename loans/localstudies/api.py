"""HTTP endpoints of local studies, mounted under /localstudies by loans/app.py."""
from dataclasses import asdict

from fastapi import APIRouter, HTTPException

from loans.localstudies.desk import LocalstudiesDesk
from loans.localstudies.errors import LocalstudiesInputError, LocalstudiesNotFound, LocalstudiesRuleBroken
from loans.localstudies.models import ArchiveCollection, ArchiveBox, ArchiveItem, ReadingRoomRequest, DigitisationJob

router = APIRouter()
desk = LocalstudiesDesk()


@router.post("/archive-collections", status_code=201)
def create_archive_collection(body: dict) -> dict:
    """Add a archive collection from the fields in the request body."""
    try:
        archive_collection = desk.add_archive_collection(ArchiveCollection(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (LocalstudiesInputError, LocalstudiesRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except LocalstudiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(archive_collection)


@router.get("/archive-collections/{archive_collection_id}")
def read_archive_collection(archive_collection_id: str) -> dict:
    """One archive collection by id."""
    try:
        return asdict(desk.find_archive_collection(archive_collection_id))
    except LocalstudiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/archive-collections")
def browse_archive_collections(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of archive collections."""
    return [asdict(x) for x in desk.list_archive_collections(min(limit, 500), max(offset, 0))]


@router.delete("/archive-collections/{archive_collection_id}", status_code=204)
def delete_archive_collection(archive_collection_id: str) -> None:
    """Delete a archive collection."""
    try:
        desk.remove_archive_collection(archive_collection_id)
    except LocalstudiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/archive-boxes", status_code=201)
def create_archive_box(body: dict) -> dict:
    """Add a archive box from the fields in the request body."""
    try:
        archive_box = desk.add_archive_box(ArchiveBox(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (LocalstudiesInputError, LocalstudiesRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except LocalstudiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(archive_box)


@router.get("/archive-boxes/{archive_box_id}")
def read_archive_box(archive_box_id: str) -> dict:
    """One archive box by id."""
    try:
        return asdict(desk.find_archive_box(archive_box_id))
    except LocalstudiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/archive-boxes")
def browse_archive_boxes(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of archive boxes."""
    return [asdict(x) for x in desk.list_archive_boxes(min(limit, 500), max(offset, 0))]


@router.get("/archive-boxes/by-archive-collection-id/{value}")
def archive_boxes_by_archive_collection_id(value: str) -> list[dict]:
    """The archive boxes that point at one archive collection."""
    return [asdict(x) for x in desk.archive_boxes_for_archive_collection_id(value)]


@router.delete("/archive-boxes/{archive_box_id}", status_code=204)
def delete_archive_box(archive_box_id: str) -> None:
    """Delete a archive box."""
    try:
        desk.remove_archive_box(archive_box_id)
    except LocalstudiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/archive-items", status_code=201)
def create_archive_item(body: dict) -> dict:
    """Add a archive item from the fields in the request body."""
    try:
        archive_item = desk.add_archive_item(ArchiveItem(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (LocalstudiesInputError, LocalstudiesRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except LocalstudiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(archive_item)


@router.get("/archive-items/{archive_item_id}")
def read_archive_item(archive_item_id: str) -> dict:
    """One archive item by id."""
    try:
        return asdict(desk.find_archive_item(archive_item_id))
    except LocalstudiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/archive-items")
def browse_archive_items(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of archive items."""
    return [asdict(x) for x in desk.list_archive_items(min(limit, 500), max(offset, 0))]


@router.get("/archive-items/by-archive-box-id/{value}")
def archive_items_by_archive_box_id(value: str) -> list[dict]:
    """The archive items that point at one archive box."""
    return [asdict(x) for x in desk.archive_items_for_archive_box_id(value)]


@router.delete("/archive-items/{archive_item_id}", status_code=204)
def delete_archive_item(archive_item_id: str) -> None:
    """Delete a archive item."""
    try:
        desk.remove_archive_item(archive_item_id)
    except LocalstudiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/reading-room-requests", status_code=201)
def create_reading_room_request(body: dict) -> dict:
    """Add a reading room request from the fields in the request body."""
    try:
        reading_room_request = desk.add_reading_room_request(ReadingRoomRequest(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (LocalstudiesInputError, LocalstudiesRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except LocalstudiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(reading_room_request)


@router.get("/reading-room-requests/{reading_room_request_id}")
def read_reading_room_request(reading_room_request_id: str) -> dict:
    """One reading room request by id."""
    try:
        return asdict(desk.find_reading_room_request(reading_room_request_id))
    except LocalstudiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/reading-room-requests")
def browse_reading_room_requests(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of reading room requests."""
    return [asdict(x) for x in desk.list_reading_room_requests(min(limit, 500), max(offset, 0))]


@router.get("/reading-room-requests/by-archive-item-id/{value}")
def reading_room_requests_by_archive_item_id(value: str) -> list[dict]:
    """The reading room requests that point at one archive item."""
    return [asdict(x) for x in desk.reading_room_requests_for_archive_item_id(value)]


@router.post("/reading-room-requests/{reading_room_request_id}/status")
def change_reading_room_request_status(reading_room_request_id: str, to: str) -> dict:
    """Move a reading room request to another status."""
    try:
        return asdict(desk.move_reading_room_request(reading_room_request_id, to))
    except LocalstudiesRuleBroken as err:
        raise HTTPException(status_code=409, detail=str(err)) from err
    except LocalstudiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/digitisation-jobs", status_code=201)
def create_digitisation_job(body: dict) -> dict:
    """Add a digitisation job from the fields in the request body."""
    try:
        digitisation_job = desk.add_digitisation_job(DigitisationJob(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (LocalstudiesInputError, LocalstudiesRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except LocalstudiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(digitisation_job)


@router.get("/digitisation-jobs/{digitisation_job_id}")
def read_digitisation_job(digitisation_job_id: str) -> dict:
    """One digitisation job by id."""
    try:
        return asdict(desk.find_digitisation_job(digitisation_job_id))
    except LocalstudiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/digitisation-jobs")
def browse_digitisation_jobs(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of digitisation jobs."""
    return [asdict(x) for x in desk.list_digitisation_jobs(min(limit, 500), max(offset, 0))]


@router.get("/digitisation-jobs/by-archive-item-id/{value}")
def digitisation_jobs_by_archive_item_id(value: str) -> list[dict]:
    """The digitisation jobs that point at one archive item."""
    return [asdict(x) for x in desk.digitisation_jobs_for_archive_item_id(value)]


@router.post("/digitisation-jobs/{digitisation_job_id}/status")
def change_digitisation_job_status(digitisation_job_id: str, to: str) -> dict:
    """Move a digitisation job to another status."""
    try:
        return asdict(desk.move_digitisation_job(digitisation_job_id, to))
    except LocalstudiesRuleBroken as err:
        raise HTTPException(status_code=409, detail=str(err)) from err
    except LocalstudiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
