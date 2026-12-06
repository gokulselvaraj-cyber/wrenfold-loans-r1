"""HTTP endpoints of statistics, mounted under /statistics by loans/app.py."""
from dataclasses import asdict

from fastapi import APIRouter, HTTPException

from loans.statistics.desk import StatisticsDesk
from loans.statistics.errors import StatisticsInputError, StatisticsNotFound, StatisticsRuleBroken
from loans.statistics.models import DailyFootfall, IssueTally, EnquiryTally, WifiSessionTally, MonthlyReturn

router = APIRouter()
desk = StatisticsDesk()


@router.post("/daily-footfall", status_code=201)
def create_daily_footfall(body: dict) -> dict:
    """Add a daily footfall from the fields in the request body."""
    try:
        daily_footfall = desk.add_daily_footfall(DailyFootfall(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (StatisticsInputError, StatisticsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except StatisticsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(daily_footfall)


@router.get("/daily-footfall/{daily_footfall_id}")
def read_daily_footfall(daily_footfall_id: str) -> dict:
    """One daily footfall by id."""
    try:
        return asdict(desk.find_daily_footfall(daily_footfall_id))
    except StatisticsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/daily-footfall")
def browse_daily_footfall(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of daily footfall."""
    return [asdict(x) for x in desk.list_daily_footfall(min(limit, 500), max(offset, 0))]


@router.get("/daily-footfall/by-branch-id/{value}")
def daily_footfall_by_branch_id(value: str) -> list[dict]:
    """The daily footfall that point at one branch."""
    return [asdict(x) for x in desk.daily_footfall_for_branch_id(value)]


@router.delete("/daily-footfall/{daily_footfall_id}", status_code=204)
def delete_daily_footfall(daily_footfall_id: str) -> None:
    """Delete a daily footfall."""
    try:
        desk.remove_daily_footfall(daily_footfall_id)
    except StatisticsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/issue-tallies", status_code=201)
def create_issue_tally(body: dict) -> dict:
    """Add a issue tally from the fields in the request body."""
    try:
        issue_tally = desk.add_issue_tally(IssueTally(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (StatisticsInputError, StatisticsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except StatisticsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(issue_tally)


@router.get("/issue-tallies/{issue_tally_id}")
def read_issue_tally(issue_tally_id: str) -> dict:
    """One issue tally by id."""
    try:
        return asdict(desk.find_issue_tally(issue_tally_id))
    except StatisticsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/issue-tallies")
def browse_issue_tallies(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of issue tallies."""
    return [asdict(x) for x in desk.list_issue_tallies(min(limit, 500), max(offset, 0))]


@router.get("/issue-tallies/by-branch-id/{value}")
def issue_tallies_by_branch_id(value: str) -> list[dict]:
    """The issue tallies that point at one branch."""
    return [asdict(x) for x in desk.issue_tallies_for_branch_id(value)]


@router.delete("/issue-tallies/{issue_tally_id}", status_code=204)
def delete_issue_tally(issue_tally_id: str) -> None:
    """Delete a issue tally."""
    try:
        desk.remove_issue_tally(issue_tally_id)
    except StatisticsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/enquiry-tallies", status_code=201)
def create_enquiry_tally(body: dict) -> dict:
    """Add a enquiry tally from the fields in the request body."""
    try:
        enquiry_tally = desk.add_enquiry_tally(EnquiryTally(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (StatisticsInputError, StatisticsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except StatisticsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(enquiry_tally)


@router.get("/enquiry-tallies/{enquiry_tally_id}")
def read_enquiry_tally(enquiry_tally_id: str) -> dict:
    """One enquiry tally by id."""
    try:
        return asdict(desk.find_enquiry_tally(enquiry_tally_id))
    except StatisticsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/enquiry-tallies")
def browse_enquiry_tallies(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of enquiry tallies."""
    return [asdict(x) for x in desk.list_enquiry_tallies(min(limit, 500), max(offset, 0))]


@router.get("/enquiry-tallies/by-branch-id/{value}")
def enquiry_tallies_by_branch_id(value: str) -> list[dict]:
    """The enquiry tallies that point at one branch."""
    return [asdict(x) for x in desk.enquiry_tallies_for_branch_id(value)]


@router.delete("/enquiry-tallies/{enquiry_tally_id}", status_code=204)
def delete_enquiry_tally(enquiry_tally_id: str) -> None:
    """Delete a enquiry tally."""
    try:
        desk.remove_enquiry_tally(enquiry_tally_id)
    except StatisticsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/wifi-session-tallies", status_code=201)
def create_wifi_session_tally(body: dict) -> dict:
    """Add a wifi session tally from the fields in the request body."""
    try:
        wifi_session_tally = desk.add_wifi_session_tally(WifiSessionTally(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (StatisticsInputError, StatisticsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except StatisticsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(wifi_session_tally)


@router.get("/wifi-session-tallies/{wifi_session_tally_id}")
def read_wifi_session_tally(wifi_session_tally_id: str) -> dict:
    """One wifi session tally by id."""
    try:
        return asdict(desk.find_wifi_session_tally(wifi_session_tally_id))
    except StatisticsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/wifi-session-tallies")
def browse_wifi_session_tallies(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of wifi session tallies."""
    return [asdict(x) for x in desk.list_wifi_session_tallies(min(limit, 500), max(offset, 0))]


@router.get("/wifi-session-tallies/by-branch-id/{value}")
def wifi_session_tallies_by_branch_id(value: str) -> list[dict]:
    """The wifi session tallies that point at one branch."""
    return [asdict(x) for x in desk.wifi_session_tallies_for_branch_id(value)]


@router.delete("/wifi-session-tallies/{wifi_session_tally_id}", status_code=204)
def delete_wifi_session_tally(wifi_session_tally_id: str) -> None:
    """Delete a wifi session tally."""
    try:
        desk.remove_wifi_session_tally(wifi_session_tally_id)
    except StatisticsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/monthly-returns", status_code=201)
def create_monthly_return(body: dict) -> dict:
    """Add a monthly return from the fields in the request body."""
    try:
        monthly_return = desk.add_monthly_return(MonthlyReturn(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (StatisticsInputError, StatisticsRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except StatisticsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(monthly_return)


@router.get("/monthly-returns/{monthly_return_id}")
def read_monthly_return(monthly_return_id: str) -> dict:
    """One monthly return by id."""
    try:
        return asdict(desk.find_monthly_return(monthly_return_id))
    except StatisticsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/monthly-returns")
def browse_monthly_returns(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of monthly returns."""
    return [asdict(x) for x in desk.list_monthly_returns(min(limit, 500), max(offset, 0))]


@router.post("/monthly-returns/{monthly_return_id}/status")
def change_monthly_return_status(monthly_return_id: str, to: str) -> dict:
    """Move a monthly return to another status."""
    try:
        return asdict(desk.move_monthly_return(monthly_return_id, to))
    except StatisticsRuleBroken as err:
        raise HTTPException(status_code=409, detail=str(err)) from err
    except StatisticsNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
