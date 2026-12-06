"""Loan endpoints used by the desk terminals."""
from fastapi import APIRouter

from loans.service import LoanService

router = APIRouter()
service = LoanService()


@router.post("/checkout")
def checkout(member_id: str, item_id: str):
    return service.checkout(member_id, item_id)


@router.post("/{loan_id}/return")
def return_item(loan_id: str):
    return service.return_item(loan_id)


@router.get("/member/{member_id}")
def member_loans(member_id: str):
    return service.loans_for(member_id)
