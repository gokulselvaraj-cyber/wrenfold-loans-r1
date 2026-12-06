"""HTTP endpoints of acquisitions, mounted under /acquisitions by loans/app.py."""
from dataclasses import asdict

from fastapi import APIRouter, HTTPException

from loans.acquisitions.desk import AcquisitionsDesk
from loans.acquisitions.errors import AcquisitionsInputError, AcquisitionsNotFound, AcquisitionsRuleBroken
from loans.acquisitions.models import Supplier, Fund, PurchaseOrder, OrderLine, SupplierInvoice

router = APIRouter()
desk = AcquisitionsDesk()


@router.post("/suppliers", status_code=201)
def create_supplier(body: dict) -> dict:
    """Add a supplier from the fields in the request body."""
    try:
        supplier = desk.add_supplier(Supplier(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (AcquisitionsInputError, AcquisitionsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except AcquisitionsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(supplier)


@router.get("/suppliers/{supplier_id}")
def read_supplier(supplier_id: str) -> dict:
    """One supplier by id."""
    try:
        return asdict(desk.find_supplier(supplier_id))
    except AcquisitionsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/suppliers")
def browse_suppliers(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of suppliers."""
    return [asdict(x) for x in desk.list_suppliers(min(limit, 500), max(offset, 0))]


@router.delete("/suppliers/{supplier_id}", status_code=204)
def delete_supplier(supplier_id: str) -> None:
    """Delete a supplier."""
    try:
        desk.remove_supplier(supplier_id)
    except AcquisitionsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/funds", status_code=201)
def create_fund(body: dict) -> dict:
    """Add a fund from the fields in the request body."""
    try:
        fund = desk.add_fund(Fund(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (AcquisitionsInputError, AcquisitionsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except AcquisitionsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(fund)


@router.get("/funds/{fund_id}")
def read_fund(fund_id: str) -> dict:
    """One fund by id."""
    try:
        return asdict(desk.find_fund(fund_id))
    except AcquisitionsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/funds")
def browse_funds(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of funds."""
    return [asdict(x) for x in desk.list_funds(min(limit, 500), max(offset, 0))]


@router.delete("/funds/{fund_id}", status_code=204)
def delete_fund(fund_id: str) -> None:
    """Delete a fund."""
    try:
        desk.remove_fund(fund_id)
    except AcquisitionsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/purchase-orders", status_code=201)
def create_purchase_order(body: dict) -> dict:
    """Add a purchase order from the fields in the request body."""
    try:
        purchase_order = desk.add_purchase_order(PurchaseOrder(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (AcquisitionsInputError, AcquisitionsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except AcquisitionsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(purchase_order)


@router.get("/purchase-orders/{purchase_order_id}")
def read_purchase_order(purchase_order_id: str) -> dict:
    """One purchase order by id."""
    try:
        return asdict(desk.find_purchase_order(purchase_order_id))
    except AcquisitionsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/purchase-orders")
def browse_purchase_orders(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of purchase orders."""
    return [asdict(x) for x in desk.list_purchase_orders(min(limit, 500), max(offset, 0))]


@router.get("/purchase-orders/by-supplier-id/{value}")
def purchase_orders_by_supplier_id(value: str) -> list[dict]:
    """The purchase orders that point at one supplier."""
    return [asdict(x) for x in desk.purchase_orders_for_supplier_id(value)]


@router.get("/purchase-orders/by-fund-id/{value}")
def purchase_orders_by_fund_id(value: str) -> list[dict]:
    """The purchase orders that point at one fund."""
    return [asdict(x) for x in desk.purchase_orders_for_fund_id(value)]


@router.post("/purchase-orders/{purchase_order_id}/status")
def change_purchase_order_status(purchase_order_id: str, to: str) -> dict:
    """Move a purchase order to another status."""
    try:
        return asdict(desk.move_purchase_order(purchase_order_id, to))
    except AcquisitionsRuleBroken as err:
        raise HTTPException(status_code=409, detail=str(err)) from err
    except AcquisitionsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/order-lines", status_code=201)
def create_order_line(body: dict) -> dict:
    """Add a order line from the fields in the request body."""
    try:
        order_line = desk.add_order_line(OrderLine(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (AcquisitionsInputError, AcquisitionsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except AcquisitionsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(order_line)


@router.get("/order-lines/{order_line_id}")
def read_order_line(order_line_id: str) -> dict:
    """One order line by id."""
    try:
        return asdict(desk.find_order_line(order_line_id))
    except AcquisitionsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/order-lines")
def browse_order_lines(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of order lines."""
    return [asdict(x) for x in desk.list_order_lines(min(limit, 500), max(offset, 0))]


@router.get("/order-lines/by-purchase-order-id/{value}")
def order_lines_by_purchase_order_id(value: str) -> list[dict]:
    """The order lines that point at one purchase order."""
    return [asdict(x) for x in desk.order_lines_for_purchase_order_id(value)]


@router.get("/order-lines/by-edition-id/{value}")
def order_lines_by_edition_id(value: str) -> list[dict]:
    """The order lines that point at one edition."""
    return [asdict(x) for x in desk.order_lines_for_edition_id(value)]


@router.delete("/order-lines/{order_line_id}", status_code=204)
def delete_order_line(order_line_id: str) -> None:
    """Delete a order line."""
    try:
        desk.remove_order_line(order_line_id)
    except AcquisitionsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/supplier-invoices", status_code=201)
def create_supplier_invoice(body: dict) -> dict:
    """Add a supplier invoice from the fields in the request body."""
    try:
        supplier_invoice = desk.add_supplier_invoice(SupplierInvoice(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (AcquisitionsInputError, AcquisitionsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except AcquisitionsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(supplier_invoice)


@router.get("/supplier-invoices/{supplier_invoice_id}")
def read_supplier_invoice(supplier_invoice_id: str) -> dict:
    """One supplier invoice by id."""
    try:
        return asdict(desk.find_supplier_invoice(supplier_invoice_id))
    except AcquisitionsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/supplier-invoices")
def browse_supplier_invoices(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of supplier invoices."""
    return [asdict(x) for x in desk.list_supplier_invoices(min(limit, 500), max(offset, 0))]


@router.get("/supplier-invoices/by-purchase-order-id/{value}")
def supplier_invoices_by_purchase_order_id(value: str) -> list[dict]:
    """The supplier invoices that point at one purchase order."""
    return [asdict(x) for x in desk.supplier_invoices_for_purchase_order_id(value)]


@router.delete("/supplier-invoices/{supplier_invoice_id}", status_code=204)
def delete_supplier_invoice(supplier_invoice_id: str) -> None:
    """Delete a supplier invoice."""
    try:
        desk.remove_supplier_invoice(supplier_invoice_id)
    except AcquisitionsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
