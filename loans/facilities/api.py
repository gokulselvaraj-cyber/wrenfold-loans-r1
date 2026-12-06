"""HTTP endpoints of facilities, mounted under /facilities by loans/app.py."""
from dataclasses import asdict

from fastapi import APIRouter, HTTPException

from loans.facilities.desk import FacilitiesDesk
from loans.facilities.errors import FacilitiesInputError, FacilitiesNotFound, FacilitiesRuleBroken
from loans.facilities.models import Building, BuildingAsset, FaultReport, ServiceContract, SafetyInspection

router = APIRouter()
desk = FacilitiesDesk()


@router.post("/buildings", status_code=201)
def create_building(body: dict) -> dict:
    """Add a building from the fields in the request body."""
    try:
        building = desk.add_building(Building(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (FacilitiesInputError, FacilitiesRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except FacilitiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(building)


@router.get("/buildings/{building_id}")
def read_building(building_id: str) -> dict:
    """One building by id."""
    try:
        return asdict(desk.find_building(building_id))
    except FacilitiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/buildings")
def browse_buildings(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of buildings."""
    return [asdict(x) for x in desk.list_buildings(min(limit, 500), max(offset, 0))]


@router.get("/buildings/by-branch-id/{value}")
def buildings_by_branch_id(value: str) -> list[dict]:
    """The buildings that point at one branch."""
    return [asdict(x) for x in desk.buildings_for_branch_id(value)]


@router.delete("/buildings/{building_id}", status_code=204)
def delete_building(building_id: str) -> None:
    """Delete a building."""
    try:
        desk.remove_building(building_id)
    except FacilitiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/building-assets", status_code=201)
def create_building_asset(body: dict) -> dict:
    """Add a building asset from the fields in the request body."""
    try:
        building_asset = desk.add_building_asset(BuildingAsset(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (FacilitiesInputError, FacilitiesRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except FacilitiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(building_asset)


@router.get("/building-assets/{building_asset_id}")
def read_building_asset(building_asset_id: str) -> dict:
    """One building asset by id."""
    try:
        return asdict(desk.find_building_asset(building_asset_id))
    except FacilitiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/building-assets")
def browse_building_assets(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of building assets."""
    return [asdict(x) for x in desk.list_building_assets(min(limit, 500), max(offset, 0))]


@router.get("/building-assets/by-building-id/{value}")
def building_assets_by_building_id(value: str) -> list[dict]:
    """The building assets that point at one building."""
    return [asdict(x) for x in desk.building_assets_for_building_id(value)]


@router.delete("/building-assets/{building_asset_id}", status_code=204)
def delete_building_asset(building_asset_id: str) -> None:
    """Delete a building asset."""
    try:
        desk.remove_building_asset(building_asset_id)
    except FacilitiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/fault-reports", status_code=201)
def create_fault_report(body: dict) -> dict:
    """Add a fault report from the fields in the request body."""
    try:
        fault_report = desk.add_fault_report(FaultReport(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (FacilitiesInputError, FacilitiesRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except FacilitiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(fault_report)


@router.get("/fault-reports/{fault_report_id}")
def read_fault_report(fault_report_id: str) -> dict:
    """One fault report by id."""
    try:
        return asdict(desk.find_fault_report(fault_report_id))
    except FacilitiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/fault-reports")
def browse_fault_reports(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of fault reports."""
    return [asdict(x) for x in desk.list_fault_reports(min(limit, 500), max(offset, 0))]


@router.get("/fault-reports/by-building-asset-id/{value}")
def fault_reports_by_building_asset_id(value: str) -> list[dict]:
    """The fault reports that point at one building asset."""
    return [asdict(x) for x in desk.fault_reports_for_building_asset_id(value)]


@router.post("/fault-reports/{fault_report_id}/status")
def change_fault_report_status(fault_report_id: str, to: str) -> dict:
    """Move a fault report to another status."""
    try:
        return asdict(desk.move_fault_report(fault_report_id, to))
    except FacilitiesRuleBroken as err:
        raise HTTPException(status_code=409, detail=str(err)) from err
    except FacilitiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/service-contracts", status_code=201)
def create_service_contract(body: dict) -> dict:
    """Add a service contract from the fields in the request body."""
    try:
        service_contract = desk.add_service_contract(ServiceContract(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (FacilitiesInputError, FacilitiesRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except FacilitiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(service_contract)


@router.get("/service-contracts/{service_contract_id}")
def read_service_contract(service_contract_id: str) -> dict:
    """One service contract by id."""
    try:
        return asdict(desk.find_service_contract(service_contract_id))
    except FacilitiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/service-contracts")
def browse_service_contracts(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of service contracts."""
    return [asdict(x) for x in desk.list_service_contracts(min(limit, 500), max(offset, 0))]


@router.delete("/service-contracts/{service_contract_id}", status_code=204)
def delete_service_contract(service_contract_id: str) -> None:
    """Delete a service contract."""
    try:
        desk.remove_service_contract(service_contract_id)
    except FacilitiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.post("/safety-inspections", status_code=201)
def create_safety_inspection(body: dict) -> dict:
    """Add a safety inspection from the fields in the request body."""
    try:
        safety_inspection = desk.add_safety_inspection(SafetyInspection(**body))
    except TypeError as err:
        raise HTTPException(status_code=422, detail="unknown or missing field") from err
    except (FacilitiesInputError, FacilitiesRuleBroken) as err:
        raise HTTPException(status_code=422, detail=str(err)) from err
    except FacilitiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
    return asdict(safety_inspection)


@router.get("/safety-inspections/{safety_inspection_id}")
def read_safety_inspection(safety_inspection_id: str) -> dict:
    """One safety inspection by id."""
    try:
        return asdict(desk.find_safety_inspection(safety_inspection_id))
    except FacilitiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err


@router.get("/safety-inspections")
def browse_safety_inspections(limit: int = 100, offset: int = 0) -> list[dict]:
    """A page of safety inspections."""
    return [asdict(x) for x in desk.list_safety_inspections(min(limit, 500), max(offset, 0))]


@router.get("/safety-inspections/by-building-id/{value}")
def safety_inspections_by_building_id(value: str) -> list[dict]:
    """The safety inspections that point at one building."""
    return [asdict(x) for x in desk.safety_inspections_for_building_id(value)]


@router.delete("/safety-inspections/{safety_inspection_id}", status_code=204)
def delete_safety_inspection(safety_inspection_id: str) -> None:
    """Delete a safety inspection."""
    try:
        desk.remove_safety_inspection(safety_inspection_id)
    except FacilitiesNotFound as err:
        raise HTTPException(status_code=404, detail=str(err)) from err
