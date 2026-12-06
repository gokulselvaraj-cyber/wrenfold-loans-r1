"""Storage of facilities in the branch database (tables in sql/facilities.sql)."""
from loans.facilities.models import Building, BuildingAsset, FaultReport, ServiceContract, SafetyInspection
from loans.storage import branch_db


class BuildingStore:
    """Building records in table facilities_buildings."""

    def add(self, building: Building) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO facilities_buildings (id, branch_id, label, built_year, listed) "
                "VALUES (?, ?, ?, ?, ?)",
                building.as_row(),
            )

    def get(self, building_id: str) -> Building | None:
        with branch_db() as db:
            row = db.execute("SELECT id, branch_id, label, built_year, listed FROM facilities_buildings WHERE id = ?", (building_id,)).fetchone()
        return Building.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[Building]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, label, built_year, listed FROM facilities_buildings ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [Building.from_row(r) for r in rows]

    def by_branch_id(self, value: str) -> list[Building]:
        with branch_db() as db:
            rows = db.execute("SELECT id, branch_id, label, built_year, listed FROM facilities_buildings WHERE branch_id = ? ORDER BY id", (value,)).fetchall()
        return [Building.from_row(r) for r in rows]

    def remove(self, building_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM facilities_buildings WHERE id = ?", (building_id,))


class BuildingAssetStore:
    """BuildingAsset records in table facilities_building_assets."""

    def add(self, building_asset: BuildingAsset) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO facilities_building_assets (id, building_id, asset_tag, kind_code, installed_on) "
                "VALUES (?, ?, ?, ?, ?)",
                building_asset.as_row(),
            )

    def get(self, building_asset_id: str) -> BuildingAsset | None:
        with branch_db() as db:
            row = db.execute("SELECT id, building_id, asset_tag, kind_code, installed_on FROM facilities_building_assets WHERE id = ?", (building_asset_id,)).fetchone()
        return BuildingAsset.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[BuildingAsset]:
        with branch_db() as db:
            rows = db.execute("SELECT id, building_id, asset_tag, kind_code, installed_on FROM facilities_building_assets ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [BuildingAsset.from_row(r) for r in rows]

    def by_building_id(self, value: str) -> list[BuildingAsset]:
        with branch_db() as db:
            rows = db.execute("SELECT id, building_id, asset_tag, kind_code, installed_on FROM facilities_building_assets WHERE building_id = ? ORDER BY id", (value,)).fetchall()
        return [BuildingAsset.from_row(r) for r in rows]

    def remove(self, building_asset_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM facilities_building_assets WHERE id = ?", (building_asset_id,))


class FaultReportStore:
    """FaultReport records in table facilities_fault_reports."""

    def add(self, fault_report: FaultReport) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO facilities_fault_reports (id, building_asset_id, reported_on, priority, status) "
                "VALUES (?, ?, ?, ?, ?)",
                fault_report.as_row(),
            )

    def get(self, fault_report_id: str) -> FaultReport | None:
        with branch_db() as db:
            row = db.execute("SELECT id, building_asset_id, reported_on, priority, status FROM facilities_fault_reports WHERE id = ?", (fault_report_id,)).fetchone()
        return FaultReport.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[FaultReport]:
        with branch_db() as db:
            rows = db.execute("SELECT id, building_asset_id, reported_on, priority, status FROM facilities_fault_reports ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [FaultReport.from_row(r) for r in rows]

    def by_building_asset_id(self, value: str) -> list[FaultReport]:
        with branch_db() as db:
            rows = db.execute("SELECT id, building_asset_id, reported_on, priority, status FROM facilities_fault_reports WHERE building_asset_id = ? ORDER BY id", (value,)).fetchall()
        return [FaultReport.from_row(r) for r in rows]

    def in_status(self, status: str) -> list[FaultReport]:
        with branch_db() as db:
            rows = db.execute("SELECT id, building_asset_id, reported_on, priority, status FROM facilities_fault_reports WHERE status = ? ORDER BY id", (status,)).fetchall()
        return [FaultReport.from_row(r) for r in rows]

    def set_status(self, fault_report_id: str, status: str) -> None:
        with branch_db() as db:
            db.execute("UPDATE facilities_fault_reports SET status = ? WHERE id = ?", (status, fault_report_id))


class ServiceContractStore:
    """ServiceContract records in table facilities_service_contracts."""

    def add(self, service_contract: ServiceContract) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO facilities_service_contracts (id, contractor_code, kind_code, starts_on, ends_on, annual_pence) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                service_contract.as_row(),
            )

    def get(self, service_contract_id: str) -> ServiceContract | None:
        with branch_db() as db:
            row = db.execute("SELECT id, contractor_code, kind_code, starts_on, ends_on, annual_pence FROM facilities_service_contracts WHERE id = ?", (service_contract_id,)).fetchone()
        return ServiceContract.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[ServiceContract]:
        with branch_db() as db:
            rows = db.execute("SELECT id, contractor_code, kind_code, starts_on, ends_on, annual_pence FROM facilities_service_contracts ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [ServiceContract.from_row(r) for r in rows]

    def remove(self, service_contract_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM facilities_service_contracts WHERE id = ?", (service_contract_id,))


class SafetyInspectionStore:
    """SafetyInspection records in table facilities_safety_inspections."""

    def add(self, safety_inspection: SafetyInspection) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO facilities_safety_inspections (id, building_id, inspected_on, kind_code, passed) "
                "VALUES (?, ?, ?, ?, ?)",
                safety_inspection.as_row(),
            )

    def get(self, safety_inspection_id: str) -> SafetyInspection | None:
        with branch_db() as db:
            row = db.execute("SELECT id, building_id, inspected_on, kind_code, passed FROM facilities_safety_inspections WHERE id = ?", (safety_inspection_id,)).fetchone()
        return SafetyInspection.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[SafetyInspection]:
        with branch_db() as db:
            rows = db.execute("SELECT id, building_id, inspected_on, kind_code, passed FROM facilities_safety_inspections ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [SafetyInspection.from_row(r) for r in rows]

    def by_building_id(self, value: str) -> list[SafetyInspection]:
        with branch_db() as db:
            rows = db.execute("SELECT id, building_id, inspected_on, kind_code, passed FROM facilities_safety_inspections WHERE building_id = ? ORDER BY id", (value,)).fetchall()
        return [SafetyInspection.from_row(r) for r in rows]

    def remove(self, safety_inspection_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM facilities_safety_inspections WHERE id = ?", (safety_inspection_id,))
