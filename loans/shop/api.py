"""HTTP endpoints of branch shop, mounted under /shop by loans/app.py."""
from dataclasses import asdict

from fastapi import APIRouter, HTTPException

from loans.shop.desk import ShopDesk
from loans.shop.errors import ShopInputError, ShopNotFound, ShopRuleBroken
from loans.shop.models import Till, TillSession, SaleItem, Sale, SaleLine

router = APIRouter()
desk = ShopDesk()


@router.post("/tills", status_code=201)
def create_till(body: dict) -> dict:
    """Add a till from the fields in the request body."""
    try:
        till = desk.add_till(Till(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (ShopInputError, ShopRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except ShopNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(till)


@router.get("/tills/{till_id}")
def read_till(till_id: str) -> dict:
    """One till by id."""
    try:
        return asdict(desk.find_till(till_id))
    except ShopNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/tills")
def browse_tills(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of tills."""
    return [asdict(x) for x in desk.list_tills(min(limit, 500), max(offset, 0))]


@router.get("/tills/by-branch-id/{value}")
def tills_by_branch_id(value: str) -> list[dict]:
    """The tills that point at one branch."""
    return [asdict(x) for x in desk.tills_for_branch_id(value)]


@router.delete("/tills/{till_id}", status_code=204)
def delete_till(till_id: str) -> None:
    """Delete a till."""
    try:
        desk.remove_till(till_id)
    except ShopNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/till-sessions", status_code=201)
def create_till_session(body: dict) -> dict:
    """Add a till session from the fields in the request body."""
    try:
        till_session = desk.add_till_session(TillSession(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (ShopInputError, ShopRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except ShopNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(till_session)


@router.get("/till-sessions/{till_session_id}")
def read_till_session(till_session_id: str) -> dict:
    """One till session by id."""
    try:
        return asdict(desk.find_till_session(till_session_id))
    except ShopNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/till-sessions")
def browse_till_sessions(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of till sessions."""
    return [asdict(x) for x in desk.list_till_sessions(min(limit, 500), max(offset, 0))]


@router.get("/till-sessions/by-till-id/{value}")
def till_sessions_by_till_id(value: str) -> list[dict]:
    """The till sessions that point at one till."""
    return [asdict(x) for x in desk.till_sessions_for_till_id(value)]


@router.post("/till-sessions/{till_session_id}/status")
def change_till_session_status(till_session_id: str, to: str) -> dict:
    """Move a till session to another status."""
    try:
        return asdict(desk.move_till_session(till_session_id, to))
    except ShopRuleBroken as err:
        raise HTTPException(status_code=409, detail=str(err)) from err
    except ShopNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/sale-items", status_code=201)
def create_sale_item(body: dict) -> dict:
    """Add a sale item from the fields in the request body."""
    try:
        sale_item = desk.add_sale_item(SaleItem(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (ShopInputError, ShopRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except ShopNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(sale_item)


@router.get("/sale-items/{sale_item_id}")
def read_sale_item(sale_item_id: str) -> dict:
    """One sale item by id."""
    try:
        return asdict(desk.find_sale_item(sale_item_id))
    except ShopNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/sale-items")
def browse_sale_items(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of sale items."""
    return [asdict(x) for x in desk.list_sale_items(min(limit, 500), max(offset, 0))]


@router.delete("/sale-items/{sale_item_id}", status_code=204)
def delete_sale_item(sale_item_id: str) -> None:
    """Delete a sale item."""
    try:
        desk.remove_sale_item(sale_item_id)
    except ShopNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/sales", status_code=201)
def create_sale(body: dict) -> dict:
    """Add a sale from the fields in the request body."""
    try:
        sale = desk.add_sale(Sale(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (ShopInputError, ShopRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except ShopNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(sale)


@router.get("/sales/{sale_id}")
def read_sale(sale_id: str) -> dict:
    """One sale by id."""
    try:
        return asdict(desk.find_sale(sale_id))
    except ShopNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/sales")
def browse_sales(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of sales."""
    return [asdict(x) for x in desk.list_sales(min(limit, 500), max(offset, 0))]


@router.get("/sales/by-till-session-id/{value}")
def sales_by_till_session_id(value: str) -> list[dict]:
    """The sales that point at one till session."""
    return [asdict(x) for x in desk.sales_for_till_session_id(value)]


@router.delete("/sales/{sale_id}", status_code=204)
def delete_sale(sale_id: str) -> None:
    """Delete a sale."""
    try:
        desk.remove_sale(sale_id)
    except ShopNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/sale-lines", status_code=201)
def create_sale_line(body: dict) -> dict:
    """Add a sale line from the fields in the request body."""
    try:
        sale_line = desk.add_sale_line(SaleLine(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (ShopInputError, ShopRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except ShopNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(sale_line)


@router.get("/sale-lines/{sale_line_id}")
def read_sale_line(sale_line_id: str) -> dict:
    """One sale line by id."""
    try:
        return asdict(desk.find_sale_line(sale_line_id))
    except ShopNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/sale-lines")
def browse_sale_lines(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of sale lines."""
    return [asdict(x) for x in desk.list_sale_lines(min(limit, 500), max(offset, 0))]


@router.get("/sale-lines/by-sale-id/{value}")
def sale_lines_by_sale_id(value: str) -> list[dict]:
    """The sale lines that point at one sale."""
    return [asdict(x) for x in desk.sale_lines_for_sale_id(value)]


@router.get("/sale-lines/by-sale-item-id/{value}")
def sale_lines_by_sale_item_id(value: str) -> list[dict]:
    """The sale lines that point at one sale item."""
    return [asdict(x) for x in desk.sale_lines_for_sale_item_id(value)]


@router.delete("/sale-lines/{sale_line_id}", status_code=204)
def delete_sale_line(sale_line_id: str) -> None:
    """Delete a sale line."""
    try:
        desk.remove_sale_line(sale_line_id)
    except ShopNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
