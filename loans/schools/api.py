"""HTTP endpoints of schools library service, mounted under /schools by loans/app.py."""
from dataclasses import asdict

from fastapi import APIRouter, HTTPException

from loans.schools.desk import SchoolsDesk
from loans.schools.errors import SchoolsInputError, SchoolsNotFound, SchoolsRuleBroken
from loans.schools.models import SchoolAccount, ExchangeRound, TopicBox, TopicBoxItem, SchoolVisit

router = APIRouter()
desk = SchoolsDesk()


@router.post("/school-accounts", status_code=201)
def create_school_account(body: dict) -> dict:
    """Add a school account from the fields in the request body."""
    try:
        school_account = desk.add_school_account(SchoolAccount(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (SchoolsInputError, SchoolsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except SchoolsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(school_account)


@router.get("/school-accounts/{school_account_id}")
def read_school_account(school_account_id: str) -> dict:
    """One school account by id."""
    try:
        return asdict(desk.find_school_account(school_account_id))
    except SchoolsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/school-accounts")
def browse_school_accounts(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of school accounts."""
    return [asdict(x) for x in desk.list_school_accounts(min(limit, 500), max(offset, 0))]


@router.delete("/school-accounts/{school_account_id}", status_code=204)
def delete_school_account(school_account_id: str) -> None:
    """Delete a school account."""
    try:
        desk.remove_school_account(school_account_id)
    except SchoolsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/exchange-rounds", status_code=201)
def create_exchange_round(body: dict) -> dict:
    """Add a exchange round from the fields in the request body."""
    try:
        exchange_round = desk.add_exchange_round(ExchangeRound(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (SchoolsInputError, SchoolsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except SchoolsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(exchange_round)


@router.get("/exchange-rounds/{exchange_round_id}")
def read_exchange_round(exchange_round_id: str) -> dict:
    """One exchange round by id."""
    try:
        return asdict(desk.find_exchange_round(exchange_round_id))
    except SchoolsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/exchange-rounds")
def browse_exchange_rounds(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of exchange rounds."""
    return [asdict(x) for x in desk.list_exchange_rounds(min(limit, 500), max(offset, 0))]


@router.delete("/exchange-rounds/{exchange_round_id}", status_code=204)
def delete_exchange_round(exchange_round_id: str) -> None:
    """Delete a exchange round."""
    try:
        desk.remove_exchange_round(exchange_round_id)
    except SchoolsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/topic-boxes", status_code=201)
def create_topic_box(body: dict) -> dict:
    """Add a topic box from the fields in the request body."""
    try:
        topic_box = desk.add_topic_box(TopicBox(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (SchoolsInputError, SchoolsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except SchoolsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(topic_box)


@router.get("/topic-boxes/{topic_box_id}")
def read_topic_box(topic_box_id: str) -> dict:
    """One topic box by id."""
    try:
        return asdict(desk.find_topic_box(topic_box_id))
    except SchoolsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/topic-boxes")
def browse_topic_boxes(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of topic boxes."""
    return [asdict(x) for x in desk.list_topic_boxes(min(limit, 500), max(offset, 0))]


@router.get("/topic-boxes/by-school-account-id/{value}")
def topic_boxes_by_school_account_id(value: str) -> list[dict]:
    """The topic boxes that point at one school account."""
    return [asdict(x) for x in desk.topic_boxes_for_school_account_id(value)]


@router.get("/topic-boxes/by-exchange-round-id/{value}")
def topic_boxes_by_exchange_round_id(value: str) -> list[dict]:
    """The topic boxes that point at one exchange round."""
    return [asdict(x) for x in desk.topic_boxes_for_exchange_round_id(value)]


@router.post("/topic-boxes/{topic_box_id}/status")
def change_topic_box_status(topic_box_id: str, to: str) -> dict:
    """Move a topic box to another status."""
    try:
        return asdict(desk.move_topic_box(topic_box_id, to))
    except SchoolsRuleBroken as err:
        raise HTTPException(status_code=409, detail=str(err)) from err
    except SchoolsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/topic-box-items", status_code=201)
def create_topic_box_item(body: dict) -> dict:
    """Add a topic box item from the fields in the request body."""
    try:
        topic_box_item = desk.add_topic_box_item(TopicBoxItem(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (SchoolsInputError, SchoolsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except SchoolsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(topic_box_item)


@router.get("/topic-box-items/{topic_box_item_id}")
def read_topic_box_item(topic_box_item_id: str) -> dict:
    """One topic box item by id."""
    try:
        return asdict(desk.find_topic_box_item(topic_box_item_id))
    except SchoolsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/topic-box-items")
def browse_topic_box_items(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of topic box items."""
    return [asdict(x) for x in desk.list_topic_box_items(min(limit, 500), max(offset, 0))]


@router.get("/topic-box-items/by-topic-box-id/{value}")
def topic_box_items_by_topic_box_id(value: str) -> list[dict]:
    """The topic box items that point at one topic box."""
    return [asdict(x) for x in desk.topic_box_items_for_topic_box_id(value)]


@router.get("/topic-box-items/by-copy-id/{value}")
def topic_box_items_by_copy_id(value: str) -> list[dict]:
    """The topic box items that point at one copy."""
    return [asdict(x) for x in desk.topic_box_items_for_copy_id(value)]


@router.delete("/topic-box-items/{topic_box_item_id}", status_code=204)
def delete_topic_box_item(topic_box_item_id: str) -> None:
    """Delete a topic box item."""
    try:
        desk.remove_topic_box_item(topic_box_item_id)
    except SchoolsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/school-visits", status_code=201)
def create_school_visit(body: dict) -> dict:
    """Add a school visit from the fields in the request body."""
    try:
        school_visit = desk.add_school_visit(SchoolVisit(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (SchoolsInputError, SchoolsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except SchoolsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(school_visit)


@router.get("/school-visits/{school_visit_id}")
def read_school_visit(school_visit_id: str) -> dict:
    """One school visit by id."""
    try:
        return asdict(desk.find_school_visit(school_visit_id))
    except SchoolsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/school-visits")
def browse_school_visits(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of school visits."""
    return [asdict(x) for x in desk.list_school_visits(min(limit, 500), max(offset, 0))]


@router.get("/school-visits/by-school-account-id/{value}")
def school_visits_by_school_account_id(value: str) -> list[dict]:
    """The school visits that point at one school account."""
    return [asdict(x) for x in desk.school_visits_for_school_account_id(value)]


@router.delete("/school-visits/{school_visit_id}", status_code=204)
def delete_school_visit(school_visit_id: str) -> None:
    """Delete a school visit."""
    try:
        desk.remove_school_visit(school_visit_id)
    except SchoolsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
