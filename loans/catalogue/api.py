"""HTTP endpoints of catalogue, mounted under /catalogue by loans/app.py."""
from dataclasses import asdict

from fastapi import APIRouter, HTTPException

from loans.catalogue.desk import CatalogueDesk
from loans.catalogue.errors import CatalogueInputError, CatalogueNotFound, CatalogueRuleBroken
from loans.catalogue.models import Subject, Work, Series, Edition, Copy

router = APIRouter()
desk = CatalogueDesk()


@router.post("/subjects", status_code=201)
def create_subject(body: dict) -> dict:
    """Add a subject from the fields in the request body."""
    try:
        subject = desk.add_subject(Subject(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (CatalogueInputError, CatalogueRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except CatalogueNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(subject)


@router.get("/subjects/{subject_id}")
def read_subject(subject_id: str) -> dict:
    """One subject by id."""
    try:
        return asdict(desk.find_subject(subject_id))
    except CatalogueNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/subjects")
def browse_subjects(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of subjects."""
    return [asdict(x) for x in desk.list_subjects(min(limit, 500), max(offset, 0))]


@router.get("/subjects/by-parent-id/{value}")
def subjects_by_parent_id(value: str) -> list[dict]:
    """The subjects that point at one subject."""
    return [asdict(x) for x in desk.subjects_for_parent_id(value)]


@router.delete("/subjects/{subject_id}", status_code=204)
def delete_subject(subject_id: str) -> None:
    """Delete a subject."""
    try:
        desk.remove_subject(subject_id)
    except CatalogueNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/works", status_code=201)
def create_work(body: dict) -> dict:
    """Add a work from the fields in the request body."""
    try:
        work = desk.add_work(Work(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (CatalogueInputError, CatalogueRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except CatalogueNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(work)


@router.get("/works/{work_id}")
def read_work(work_id: str) -> dict:
    """One work by id."""
    try:
        return asdict(desk.find_work(work_id))
    except CatalogueNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/works")
def browse_works(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of works."""
    return [asdict(x) for x in desk.list_works(min(limit, 500), max(offset, 0))]


@router.get("/works/by-subject-id/{value}")
def works_by_subject_id(value: str) -> list[dict]:
    """The works that point at one subject."""
    return [asdict(x) for x in desk.works_for_subject_id(value)]


@router.delete("/works/{work_id}", status_code=204)
def delete_work(work_id: str) -> None:
    """Delete a work."""
    try:
        desk.remove_work(work_id)
    except CatalogueNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/series", status_code=201)
def create_series(body: dict) -> dict:
    """Add a series from the fields in the request body."""
    try:
        series = desk.add_series(Series(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (CatalogueInputError, CatalogueRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except CatalogueNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(series)


@router.get("/series/{series_id}")
def read_series(series_id: str) -> dict:
    """One series by id."""
    try:
        return asdict(desk.find_series(series_id))
    except CatalogueNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/series")
def browse_series(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of series."""
    return [asdict(x) for x in desk.list_series(min(limit, 500), max(offset, 0))]


@router.delete("/series/{series_id}", status_code=204)
def delete_series(series_id: str) -> None:
    """Delete a series."""
    try:
        desk.remove_series(series_id)
    except CatalogueNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/editions", status_code=201)
def create_edition(body: dict) -> dict:
    """Add a edition from the fields in the request body."""
    try:
        edition = desk.add_edition(Edition(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (CatalogueInputError, CatalogueRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except CatalogueNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(edition)


@router.get("/editions/{edition_id}")
def read_edition(edition_id: str) -> dict:
    """One edition by id."""
    try:
        return asdict(desk.find_edition(edition_id))
    except CatalogueNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/editions")
def browse_editions(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of editions."""
    return [asdict(x) for x in desk.list_editions(min(limit, 500), max(offset, 0))]


@router.get("/editions/by-work-id/{value}")
def editions_by_work_id(value: str) -> list[dict]:
    """The editions that point at one work."""
    return [asdict(x) for x in desk.editions_for_work_id(value)]


@router.get("/editions/by-series-id/{value}")
def editions_by_series_id(value: str) -> list[dict]:
    """The editions that point at one series."""
    return [asdict(x) for x in desk.editions_for_series_id(value)]


@router.delete("/editions/{edition_id}", status_code=204)
def delete_edition(edition_id: str) -> None:
    """Delete a edition."""
    try:
        desk.remove_edition(edition_id)
    except CatalogueNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/copies", status_code=201)
def create_copy(body: dict) -> dict:
    """Add a copy from the fields in the request body."""
    try:
        copy = desk.add_copy(Copy(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (CatalogueInputError, CatalogueRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except CatalogueNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(copy)


@router.get("/copies/{copy_id}")
def read_copy(copy_id: str) -> dict:
    """One copy by id."""
    try:
        return asdict(desk.find_copy(copy_id))
    except CatalogueNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/copies")
def browse_copies(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of copies."""
    return [asdict(x) for x in desk.list_copies(min(limit, 500), max(offset, 0))]


@router.get("/copies/by-edition-id/{value}")
def copies_by_edition_id(value: str) -> list[dict]:
    """The copies that point at one edition."""
    return [asdict(x) for x in desk.copies_for_edition_id(value)]


@router.post("/copies/{copy_id}/status")
def change_copy_status(copy_id: str, to: str) -> dict:
    """Move a copy to another status."""
    try:
        return asdict(desk.move_copy(copy_id, to))
    except CatalogueRuleBroken as err:
        raise HTTPException(status_code=409, detail=str(err)) from err
    except CatalogueNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
