import pytest

from loans.facilities.errors import FacilitiesInputError
from loans.facilities.models import Building, BuildingAsset, FaultReport, ServiceContract, SafetyInspection


def make_building(**changes):
    values = {'id': 'BUI-1', 'branch_id': 'REF-1', 'label': 'Value', 'built_year': 1800, 'listed': True}
    values.update(changes)
    return Building(**values)


def test_building_takes_good_values():
    make_building().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('branch_id', ''),
    ('branch_id', 'has space'),
    ('label', ''),
    ('label', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('built_year', 1799),
    ('built_year', 2101),
    ('listed', 'yes'),
])
def test_building_refuses_bad_values(field, value):
    with pytest.raises(FacilitiesInputError):
        make_building(**{field: value}).check()


def test_building_row_round_trip():
    building = make_building()
    assert Building.from_row(building.as_row()) == building


def make_building_asset(**changes):
    values = {'id': 'BUI-1', 'building_id': 'REF-1', 'asset_tag': 'AB1', 'kind_code': 'AB1', 'installed_on': '2026-01-05'}
    values.update(changes)
    return BuildingAsset(**values)


def test_building_asset_takes_good_values():
    make_building_asset().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('building_id', ''),
    ('building_id', 'has space'),
    ('asset_tag', ''),
    ('asset_tag', 'AAAAAAAAAAAAAAAAA'),
    ('asset_tag', 'ab'),
    ('kind_code', ''),
    ('kind_code', 'AAAAAAAAAAAAA'),
    ('kind_code', 'ab'),
    ('installed_on', '2026-13-01'),
    ('installed_on', ''),
])
def test_building_asset_refuses_bad_values(field, value):
    with pytest.raises(FacilitiesInputError):
        make_building_asset(**{field: value}).check()


def test_building_asset_row_round_trip():
    building_asset = make_building_asset()
    assert BuildingAsset.from_row(building_asset.as_row()) == building_asset


def make_fault_report(**changes):
    values = {'id': 'FAU-1', 'building_asset_id': 'REF-1', 'reported_on': '2026-01-05', 'priority': 1, 'status': 'reported'}
    values.update(changes)
    return FaultReport(**values)


def test_fault_report_takes_good_values():
    make_fault_report().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('building_asset_id', ''),
    ('building_asset_id', 'has space'),
    ('reported_on', '2026-13-01'),
    ('reported_on', ''),
    ('priority', 0),
    ('priority', 5),
    ('status', 'unknown'),
])
def test_fault_report_refuses_bad_values(field, value):
    with pytest.raises(FacilitiesInputError):
        make_fault_report(**{field: value}).check()


def test_fault_report_row_round_trip():
    fault_report = make_fault_report()
    assert FaultReport.from_row(fault_report.as_row()) == fault_report


def make_service_contract(**changes):
    values = {'id': 'SER-1', 'contractor_code': 'AB1', 'kind_code': 'AB1', 'starts_on': '2026-01-05', 'ends_on': '2026-01-05', 'annual_pence': 100}
    values.update(changes)
    return ServiceContract(**values)


def test_service_contract_takes_good_values():
    make_service_contract().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('contractor_code', ''),
    ('contractor_code', 'AAAAAAAAAAAAA'),
    ('contractor_code', 'ab'),
    ('kind_code', ''),
    ('kind_code', 'AAAAAAAAAAAAA'),
    ('kind_code', 'ab'),
    ('starts_on', '2026-13-01'),
    ('starts_on', ''),
    ('ends_on', '2026-13-01'),
    ('ends_on', ''),
    ('annual_pence', -1),
])
def test_service_contract_refuses_bad_values(field, value):
    with pytest.raises(FacilitiesInputError):
        make_service_contract(**{field: value}).check()


def test_service_contract_row_round_trip():
    service_contract = make_service_contract()
    assert ServiceContract.from_row(service_contract.as_row()) == service_contract


def make_safety_inspection(**changes):
    values = {'id': 'SAF-1', 'building_id': 'REF-1', 'inspected_on': '2026-01-05', 'kind_code': 'AB1', 'passed': True}
    values.update(changes)
    return SafetyInspection(**values)


def test_safety_inspection_takes_good_values():
    make_safety_inspection().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('building_id', ''),
    ('building_id', 'has space'),
    ('inspected_on', '2026-13-01'),
    ('inspected_on', ''),
    ('kind_code', ''),
    ('kind_code', 'AAAAAAAAAAAAA'),
    ('kind_code', 'ab'),
    ('passed', 'yes'),
])
def test_safety_inspection_refuses_bad_values(field, value):
    with pytest.raises(FacilitiesInputError):
        make_safety_inspection(**{field: value}).check()


def test_safety_inspection_row_round_trip():
    safety_inspection = make_safety_inspection()
    assert SafetyInspection.from_row(safety_inspection.as_row()) == safety_inspection
