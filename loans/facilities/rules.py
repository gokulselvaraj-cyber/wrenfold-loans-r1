"""Rules of facilities; the reason for each value is in docs/domains/facilities.md."""
from datetime import date

from loans.facilities.errors import FacilitiesRuleBroken
from loans.facilities.models import ServiceContract

MAX_CONTRACT_DAYS = 1827

FAULT_REPORT_MOVES = {
    'reported': ('assigned', 'closed'),
    'assigned': ('fixed',),
    'fixed': ('closed',),
    'closed': (),
}


def check_max_contract_days(service_contract: ServiceContract) -> None:
    """ends_on must fall on or after starts_on and at most MAX_CONTRACT_DAYS days later."""
    span = (date.fromisoformat(service_contract.ends_on) - date.fromisoformat(service_contract.starts_on)).days
    if span < 0:
        raise FacilitiesRuleBroken("MAX_CONTRACT_DAYS", "ends_on is before starts_on")
    if span > MAX_CONTRACT_DAYS:
        raise FacilitiesRuleBroken("MAX_CONTRACT_DAYS", f"at most {MAX_CONTRACT_DAYS} days from starts_on to ends_on")


def check_fault_report_move(current: str, wanted: str) -> None:
    """A fault report moves only along FAULT_REPORT_MOVES."""
    if wanted not in FAULT_REPORT_MOVES.get(current, ()):
        raise FacilitiesRuleBroken("FAULT_REPORT_MOVES", f"cannot move from {current} to {wanted}")
