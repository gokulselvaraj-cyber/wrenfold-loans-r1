"""HTTP endpoints of member accounts, mounted under /accounts by loans/app.py."""
from dataclasses import asdict

from fastapi import APIRouter, HTTPException

from loans.accounts.desk import AccountsDesk
from loans.accounts.errors import AccountsInputError, AccountsNotFound, AccountsRuleBroken
from loans.accounts.models import ChargeKind, MemberCharge, MemberPayment, ChargeWaiver, PaymentRefund

router = APIRouter()
desk = AccountsDesk()


@router.post("/charge-kinds", status_code=201)
def create_charge_kind(body: dict) -> dict:
    """Add a charge kind from the fields in the request body."""
    try:
        charge_kind = desk.add_charge_kind(ChargeKind(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (AccountsInputError, AccountsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except AccountsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(charge_kind)


@router.get("/charge-kinds/{charge_kind_id}")
def read_charge_kind(charge_kind_id: str) -> dict:
    """One charge kind by id."""
    try:
        return asdict(desk.find_charge_kind(charge_kind_id))
    except AccountsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/charge-kinds")
def browse_charge_kinds(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of charge kinds."""
    return [asdict(x) for x in desk.list_charge_kinds(min(limit, 500), max(offset, 0))]


@router.delete("/charge-kinds/{charge_kind_id}", status_code=204)
def delete_charge_kind(charge_kind_id: str) -> None:
    """Delete a charge kind."""
    try:
        desk.remove_charge_kind(charge_kind_id)
    except AccountsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/member-charges", status_code=201)
def create_member_charge(body: dict) -> dict:
    """Add a member charge from the fields in the request body."""
    try:
        member_charge = desk.add_member_charge(MemberCharge(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (AccountsInputError, AccountsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except AccountsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(member_charge)


@router.get("/member-charges/{member_charge_id}")
def read_member_charge(member_charge_id: str) -> dict:
    """One member charge by id."""
    try:
        return asdict(desk.find_member_charge(member_charge_id))
    except AccountsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/member-charges")
def browse_member_charges(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of member charges."""
    return [asdict(x) for x in desk.list_member_charges(min(limit, 500), max(offset, 0))]


@router.get("/member-charges/by-charge-kind-id/{value}")
def member_charges_by_charge_kind_id(value: str) -> list[dict]:
    """The member charges that point at one charge kind."""
    return [asdict(x) for x in desk.member_charges_for_charge_kind_id(value)]


@router.post("/member-charges/{member_charge_id}/status")
def change_member_charge_status(member_charge_id: str, to: str) -> dict:
    """Move a member charge to another status."""
    try:
        return asdict(desk.move_member_charge(member_charge_id, to))
    except AccountsRuleBroken as err:
        raise HTTPException(status_code=409, detail=str(err)) from err
    except AccountsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/member-payments", status_code=201)
def create_member_payment(body: dict) -> dict:
    """Add a member payment from the fields in the request body."""
    try:
        member_payment = desk.add_member_payment(MemberPayment(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (AccountsInputError, AccountsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except AccountsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(member_payment)


@router.get("/member-payments/{member_payment_id}")
def read_member_payment(member_payment_id: str) -> dict:
    """One member payment by id."""
    try:
        return asdict(desk.find_member_payment(member_payment_id))
    except AccountsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/member-payments")
def browse_member_payments(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of member payments."""
    return [asdict(x) for x in desk.list_member_payments(min(limit, 500), max(offset, 0))]


@router.delete("/member-payments/{member_payment_id}", status_code=204)
def delete_member_payment(member_payment_id: str) -> None:
    """Delete a member payment."""
    try:
        desk.remove_member_payment(member_payment_id)
    except AccountsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/charge-waivers", status_code=201)
def create_charge_waiver(body: dict) -> dict:
    """Add a charge waiver from the fields in the request body."""
    try:
        charge_waiver = desk.add_charge_waiver(ChargeWaiver(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (AccountsInputError, AccountsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except AccountsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(charge_waiver)


@router.get("/charge-waivers/{charge_waiver_id}")
def read_charge_waiver(charge_waiver_id: str) -> dict:
    """One charge waiver by id."""
    try:
        return asdict(desk.find_charge_waiver(charge_waiver_id))
    except AccountsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/charge-waivers")
def browse_charge_waivers(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of charge waivers."""
    return [asdict(x) for x in desk.list_charge_waivers(min(limit, 500), max(offset, 0))]


@router.get("/charge-waivers/by-member-charge-id/{value}")
def charge_waivers_by_member_charge_id(value: str) -> list[dict]:
    """The charge waivers that point at one member charge."""
    return [asdict(x) for x in desk.charge_waivers_for_member_charge_id(value)]


@router.delete("/charge-waivers/{charge_waiver_id}", status_code=204)
def delete_charge_waiver(charge_waiver_id: str) -> None:
    """Delete a charge waiver."""
    try:
        desk.remove_charge_waiver(charge_waiver_id)
    except AccountsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/payment-refunds", status_code=201)
def create_payment_refund(body: dict) -> dict:
    """Add a payment refund from the fields in the request body."""
    try:
        payment_refund = desk.add_payment_refund(PaymentRefund(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (AccountsInputError, AccountsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except AccountsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(payment_refund)


@router.get("/payment-refunds/{payment_refund_id}")
def read_payment_refund(payment_refund_id: str) -> dict:
    """One payment refund by id."""
    try:
        return asdict(desk.find_payment_refund(payment_refund_id))
    except AccountsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/payment-refunds")
def browse_payment_refunds(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of payment refunds."""
    return [asdict(x) for x in desk.list_payment_refunds(min(limit, 500), max(offset, 0))]


@router.get("/payment-refunds/by-member-payment-id/{value}")
def payment_refunds_by_member_payment_id(value: str) -> list[dict]:
    """The payment refunds that point at one member payment."""
    return [asdict(x) for x in desk.payment_refunds_for_member_payment_id(value)]


@router.delete("/payment-refunds/{payment_refund_id}", status_code=204)
def delete_payment_refund(payment_refund_id: str) -> None:
    """Delete a payment refund."""
    try:
        desk.remove_payment_refund(payment_refund_id)
    except AccountsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
