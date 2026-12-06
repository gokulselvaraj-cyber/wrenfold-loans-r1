"""Loan rules: checkout, return and listing."""
from datetime import date

from loans.repository import LoanRepository
from loans.terms import compute_due_date

LOAN_PERIOD_DAYS = 21


class LoanService:
    def __init__(self, repository=None):
        self.repository = repository or LoanRepository()

    def checkout(self, member_id, item_id, today=None):
        today = today or date.today()
        due_on = compute_due_date(today, LOAN_PERIOD_DAYS)
        loan = {"member_id": member_id, "item_id": item_id, "due_on": due_on.isoformat()}
        self.repository.save_loan(loan)
        return loan

    def return_item(self, loan_id):
        self.repository.close_loan(loan_id)
        return {"loan_id": loan_id, "state": "returned"}

    def loans_for(self, member_id):
        return self.repository.open_loans(member_id)
