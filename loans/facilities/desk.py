"""What the desks can do with facilities; every change is checked against its rules first."""
from loans.branches.desk import BranchesDesk
from loans.facilities.errors import FacilitiesNotFound
from loans.facilities.models import Building, BuildingAsset, FaultReport, ServiceContract, SafetyInspection
from loans.facilities.rules import check_fault_report_move, check_max_contract_days
from loans.facilities.stores import BuildingStore, BuildingAssetStore, FaultReportStore, ServiceContractStore, SafetyInspectionStore


class FacilitiesDesk:
    """Operations on facilities."""

    def __init__(self) -> None:
        self.buildings = BuildingStore()
        self.building_assets = BuildingAssetStore()
        self.fault_reports = FaultReportStore()
        self.service_contracts = ServiceContractStore()
        self.safety_inspections = SafetyInspectionStore()
        self.branches_desk = BranchesDesk()

    def add_building(self, building: Building) -> Building:
        """Check and store a new building."""
        building.check()
        self.branches_desk.find_branch(building.branch_id)
        self.buildings.add(building)
        return building

    def find_building(self, building_id: str) -> Building:
        """The building with this id."""
        building = self.buildings.get(building_id)
        if building is None:
            raise FacilitiesNotFound("building", building_id)
        return building

    def list_buildings(self, limit: int = 100, offset: int = 0) -> list[Building]:
        """One page of buildings, in id order."""
        return self.buildings.page(limit, offset)

    def buildings_for_branch_id(self, value: str) -> list[Building]:
        """The buildings whose branch_id is the given id."""
        return self.buildings.by_branch_id(value)

    def remove_building(self, building_id: str) -> None:
        """Delete a building that exists."""
        self.find_building(building_id)
        self.buildings.remove(building_id)

    def add_building_asset(self, building_asset: BuildingAsset) -> BuildingAsset:
        """Check and store a new building asset."""
        building_asset.check()
        self.find_building(building_asset.building_id)
        self.building_assets.add(building_asset)
        return building_asset

    def find_building_asset(self, building_asset_id: str) -> BuildingAsset:
        """The building asset with this id."""
        building_asset = self.building_assets.get(building_asset_id)
        if building_asset is None:
            raise FacilitiesNotFound("building asset", building_asset_id)
        return building_asset

    def list_building_assets(self, limit: int = 100, offset: int = 0) -> list[BuildingAsset]:
        """One page of building assets, in id order."""
        return self.building_assets.page(limit, offset)

    def building_assets_for_building_id(self, value: str) -> list[BuildingAsset]:
        """The building assets whose building_id is the given id."""
        return self.building_assets.by_building_id(value)

    def remove_building_asset(self, building_asset_id: str) -> None:
        """Delete a building asset that exists."""
        self.find_building_asset(building_asset_id)
        self.building_assets.remove(building_asset_id)

    def add_fault_report(self, fault_report: FaultReport) -> FaultReport:
        """Check and store a new fault report."""
        fault_report.check()
        self.find_building_asset(fault_report.building_asset_id)
        self.fault_reports.add(fault_report)
        return fault_report

    def find_fault_report(self, fault_report_id: str) -> FaultReport:
        """The fault report with this id."""
        fault_report = self.fault_reports.get(fault_report_id)
        if fault_report is None:
            raise FacilitiesNotFound("fault report", fault_report_id)
        return fault_report

    def list_fault_reports(self, limit: int = 100, offset: int = 0) -> list[FaultReport]:
        """One page of fault reports, in id order."""
        return self.fault_reports.page(limit, offset)

    def fault_reports_for_building_asset_id(self, value: str) -> list[FaultReport]:
        """The fault reports whose building_asset_id is the given id."""
        return self.fault_reports.by_building_asset_id(value)

    def move_fault_report(self, fault_report_id: str, wanted: str) -> FaultReport:
        """Move a fault report to another status, if the move is allowed."""
        fault_report = self.find_fault_report(fault_report_id)
        check_fault_report_move(fault_report.status, wanted)
        self.fault_reports.set_status(fault_report_id, wanted)
        fault_report.status = wanted
        return fault_report

    def add_service_contract(self, service_contract: ServiceContract) -> ServiceContract:
        """Check and store a new service contract."""
        service_contract.check()
        check_max_contract_days(service_contract)
        self.service_contracts.add(service_contract)
        return service_contract

    def find_service_contract(self, service_contract_id: str) -> ServiceContract:
        """The service contract with this id."""
        service_contract = self.service_contracts.get(service_contract_id)
        if service_contract is None:
            raise FacilitiesNotFound("service contract", service_contract_id)
        return service_contract

    def list_service_contracts(self, limit: int = 100, offset: int = 0) -> list[ServiceContract]:
        """One page of service contracts, in id order."""
        return self.service_contracts.page(limit, offset)

    def remove_service_contract(self, service_contract_id: str) -> None:
        """Delete a service contract that exists."""
        self.find_service_contract(service_contract_id)
        self.service_contracts.remove(service_contract_id)

    def add_safety_inspection(self, safety_inspection: SafetyInspection) -> SafetyInspection:
        """Check and store a new safety inspection."""
        safety_inspection.check()
        self.find_building(safety_inspection.building_id)
        self.safety_inspections.add(safety_inspection)
        return safety_inspection

    def find_safety_inspection(self, safety_inspection_id: str) -> SafetyInspection:
        """The safety inspection with this id."""
        safety_inspection = self.safety_inspections.get(safety_inspection_id)
        if safety_inspection is None:
            raise FacilitiesNotFound("safety inspection", safety_inspection_id)
        return safety_inspection

    def list_safety_inspections(self, limit: int = 100, offset: int = 0) -> list[SafetyInspection]:
        """One page of safety inspections, in id order."""
        return self.safety_inspections.page(limit, offset)

    def safety_inspections_for_building_id(self, value: str) -> list[SafetyInspection]:
        """The safety inspections whose building_id is the given id."""
        return self.safety_inspections.by_building_id(value)

    def remove_safety_inspection(self, safety_inspection_id: str) -> None:
        """Delete a safety inspection that exists."""
        self.find_safety_inspection(safety_inspection_id)
        self.safety_inspections.remove(safety_inspection_id)
