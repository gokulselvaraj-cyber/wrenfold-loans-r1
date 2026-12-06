"""HTTP endpoints of outreach, mounted under /outreach by loans/app.py."""
from dataclasses import asdict

from fastapi import APIRouter, HTTPException

from loans.outreach.desk import OutreachDesk
from loans.outreach.errors import OutreachInputError, OutreachNotFound, OutreachRuleBroken
from loans.outreach.models import Campaign, OutreachVisit, LeafletRun, CommunityPartner, PartnerContactLog

router = APIRouter()
desk = OutreachDesk()


@router.post("/campaigns", status_code=201)
def create_campaign(body: dict) -> dict:
    """Add a campaign from the fields in the request body."""
    try:
        campaign = desk.add_campaign(Campaign(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (OutreachInputError, OutreachRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except OutreachNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(campaign)


@router.get("/campaigns/{campaign_id}")
def read_campaign(campaign_id: str) -> dict:
    """One campaign by id."""
    try:
        return asdict(desk.find_campaign(campaign_id))
    except OutreachNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/campaigns")
def browse_campaigns(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of campaigns."""
    return [asdict(x) for x in desk.list_campaigns(min(limit, 500), max(offset, 0))]


@router.delete("/campaigns/{campaign_id}", status_code=204)
def delete_campaign(campaign_id: str) -> None:
    """Delete a campaign."""
    try:
        desk.remove_campaign(campaign_id)
    except OutreachNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/outreach-visits", status_code=201)
def create_outreach_visit(body: dict) -> dict:
    """Add a outreach visit from the fields in the request body."""
    try:
        outreach_visit = desk.add_outreach_visit(OutreachVisit(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (OutreachInputError, OutreachRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except OutreachNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(outreach_visit)


@router.get("/outreach-visits/{outreach_visit_id}")
def read_outreach_visit(outreach_visit_id: str) -> dict:
    """One outreach visit by id."""
    try:
        return asdict(desk.find_outreach_visit(outreach_visit_id))
    except OutreachNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/outreach-visits")
def browse_outreach_visits(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of outreach visits."""
    return [asdict(x) for x in desk.list_outreach_visits(min(limit, 500), max(offset, 0))]


@router.get("/outreach-visits/by-campaign-id/{value}")
def outreach_visits_by_campaign_id(value: str) -> list[dict]:
    """The outreach visits that point at one campaign."""
    return [asdict(x) for x in desk.outreach_visits_for_campaign_id(value)]


@router.delete("/outreach-visits/{outreach_visit_id}", status_code=204)
def delete_outreach_visit(outreach_visit_id: str) -> None:
    """Delete a outreach visit."""
    try:
        desk.remove_outreach_visit(outreach_visit_id)
    except OutreachNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/leaflet-runs", status_code=201)
def create_leaflet_run(body: dict) -> dict:
    """Add a leaflet run from the fields in the request body."""
    try:
        leaflet_run = desk.add_leaflet_run(LeafletRun(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (OutreachInputError, OutreachRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except OutreachNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(leaflet_run)


@router.get("/leaflet-runs/{leaflet_run_id}")
def read_leaflet_run(leaflet_run_id: str) -> dict:
    """One leaflet run by id."""
    try:
        return asdict(desk.find_leaflet_run(leaflet_run_id))
    except OutreachNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/leaflet-runs")
def browse_leaflet_runs(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of leaflet runs."""
    return [asdict(x) for x in desk.list_leaflet_runs(min(limit, 500), max(offset, 0))]


@router.get("/leaflet-runs/by-campaign-id/{value}")
def leaflet_runs_by_campaign_id(value: str) -> list[dict]:
    """The leaflet runs that point at one campaign."""
    return [asdict(x) for x in desk.leaflet_runs_for_campaign_id(value)]


@router.delete("/leaflet-runs/{leaflet_run_id}", status_code=204)
def delete_leaflet_run(leaflet_run_id: str) -> None:
    """Delete a leaflet run."""
    try:
        desk.remove_leaflet_run(leaflet_run_id)
    except OutreachNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/community-partners", status_code=201)
def create_community_partner(body: dict) -> dict:
    """Add a community partner from the fields in the request body."""
    try:
        community_partner = desk.add_community_partner(CommunityPartner(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (OutreachInputError, OutreachRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except OutreachNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(community_partner)


@router.get("/community-partners/{community_partner_id}")
def read_community_partner(community_partner_id: str) -> dict:
    """One community partner by id."""
    try:
        return asdict(desk.find_community_partner(community_partner_id))
    except OutreachNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/community-partners")
def browse_community_partners(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of community partners."""
    return [asdict(x) for x in desk.list_community_partners(min(limit, 500), max(offset, 0))]


@router.delete("/community-partners/{community_partner_id}", status_code=204)
def delete_community_partner(community_partner_id: str) -> None:
    """Delete a community partner."""
    try:
        desk.remove_community_partner(community_partner_id)
    except OutreachNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/partner-contact-logs", status_code=201)
def create_partner_contact_log(body: dict) -> dict:
    """Add a partner contact log from the fields in the request body."""
    try:
        partner_contact_log = desk.add_partner_contact_log(PartnerContactLog(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (OutreachInputError, OutreachRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except OutreachNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(partner_contact_log)


@router.get("/partner-contact-logs/{partner_contact_log_id}")
def read_partner_contact_log(partner_contact_log_id: str) -> dict:
    """One partner contact log by id."""
    try:
        return asdict(desk.find_partner_contact_log(partner_contact_log_id))
    except OutreachNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/partner-contact-logs")
def browse_partner_contact_logs(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of partner contact logs."""
    return [asdict(x) for x in desk.list_partner_contact_logs(min(limit, 500), max(offset, 0))]


@router.get("/partner-contact-logs/by-community-partner-id/{value}")
def partner_contact_logs_by_community_partner_id(value: str) -> list[dict]:
    """The partner contact logs that point at one community partner."""
    return [asdict(x) for x in desk.partner_contact_logs_for_community_partner_id(value)]


@router.delete("/partner-contact-logs/{partner_contact_log_id}", status_code=204)
def delete_partner_contact_log(partner_contact_log_id: str) -> None:
    """Delete a partner contact log."""
    try:
        desk.remove_partner_contact_log(partner_contact_log_id)
    except OutreachNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
