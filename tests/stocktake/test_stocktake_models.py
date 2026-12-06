import pytest

from loans.stocktake.errors import StocktakeInputError
from loans.stocktake.models import ShelfCount, ShelfCountLine, CountDiscrepancy, CopyWithdrawal, CopyRepair


def make_shelf_count(**changes):
    values = {'id': 'SHE-1', 'branch_id': 'REF-1', 'started_on': '2026-01-05', 'status': 'open', 'finished_on': None}
    values.update(changes)
    return ShelfCount(**values)


def test_shelf_count_takes_good_values():
    make_shelf_count().check()


def test_shelf_count_takes_a_filled_finished_on():
    make_shelf_count(finished_on='2026-01-05').check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('branch_id', ''),
    ('branch_id', 'has space'),
    ('started_on', '2026-13-01'),
    ('started_on', ''),
    ('status', 'unknown'),
    ('finished_on', '2026-13-01'),
    ('finished_on', ''),
])
def test_shelf_count_refuses_bad_values(field, value):
    with pytest.raises(StocktakeInputError):
        make_shelf_count(**{field: value}).check()


def test_shelf_count_row_round_trip():
    shelf_count = make_shelf_count()
    assert ShelfCount.from_row(shelf_count.as_row()) == shelf_count


def make_shelf_count_line(**changes):
    values = {'id': 'SHE-1', 'shelf_count_id': 'REF-1', 'shelf_mark': 'Value', 'copies_scanned': 1}
    values.update(changes)
    return ShelfCountLine(**values)


def test_shelf_count_line_takes_good_values():
    make_shelf_count_line().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('shelf_count_id', ''),
    ('shelf_count_id', 'has space'),
    ('shelf_mark', ''),
    ('shelf_mark', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('copies_scanned', -1),
    ('copies_scanned', 2001),
])
def test_shelf_count_line_refuses_bad_values(field, value):
    with pytest.raises(StocktakeInputError):
        make_shelf_count_line(**{field: value}).check()


def test_shelf_count_line_row_round_trip():
    shelf_count_line = make_shelf_count_line()
    assert ShelfCountLine.from_row(shelf_count_line.as_row()) == shelf_count_line


def make_count_discrepancy(**changes):
    values = {'id': 'COU-1', 'shelf_count_id': 'REF-1', 'copy_id': 'REF-1', 'kind_code': 'AB1'}
    values.update(changes)
    return CountDiscrepancy(**values)


def test_count_discrepancy_takes_good_values():
    make_count_discrepancy().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('shelf_count_id', ''),
    ('shelf_count_id', 'has space'),
    ('copy_id', ''),
    ('copy_id', 'has space'),
    ('kind_code', ''),
    ('kind_code', 'AAAAAAAAAAAAA'),
    ('kind_code', 'ab'),
])
def test_count_discrepancy_refuses_bad_values(field, value):
    with pytest.raises(StocktakeInputError):
        make_count_discrepancy(**{field: value}).check()


def test_count_discrepancy_row_round_trip():
    count_discrepancy = make_count_discrepancy()
    assert CountDiscrepancy.from_row(count_discrepancy.as_row()) == count_discrepancy


def make_copy_withdrawal(**changes):
    values = {'id': 'COP-1', 'copy_id': 'REF-1', 'withdrawn_on': '2026-01-05', 'reason_code': 'AB1'}
    values.update(changes)
    return CopyWithdrawal(**values)


def test_copy_withdrawal_takes_good_values():
    make_copy_withdrawal().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('copy_id', ''),
    ('copy_id', 'has space'),
    ('withdrawn_on', '2026-13-01'),
    ('withdrawn_on', ''),
    ('reason_code', ''),
    ('reason_code', 'AAAAAAAAAAAAA'),
    ('reason_code', 'ab'),
])
def test_copy_withdrawal_refuses_bad_values(field, value):
    with pytest.raises(StocktakeInputError):
        make_copy_withdrawal(**{field: value}).check()


def test_copy_withdrawal_row_round_trip():
    copy_withdrawal = make_copy_withdrawal()
    assert CopyWithdrawal.from_row(copy_withdrawal.as_row()) == copy_withdrawal


def make_copy_repair(**changes):
    values = {'id': 'COP-1', 'copy_id': 'REF-1', 'sent_on': '2026-01-05', 'binder_ref': 'AB1', 'returned_on': None}
    values.update(changes)
    return CopyRepair(**values)


def test_copy_repair_takes_good_values():
    make_copy_repair().check()


def test_copy_repair_takes_a_filled_returned_on():
    make_copy_repair(returned_on='2026-01-05').check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('copy_id', ''),
    ('copy_id', 'has space'),
    ('sent_on', '2026-13-01'),
    ('sent_on', ''),
    ('binder_ref', ''),
    ('binder_ref', 'AAAAAAAAAAAAAAAAA'),
    ('binder_ref', 'ab'),
    ('returned_on', '2026-13-01'),
    ('returned_on', ''),
])
def test_copy_repair_refuses_bad_values(field, value):
    with pytest.raises(StocktakeInputError):
        make_copy_repair(**{field: value}).check()


def test_copy_repair_row_round_trip():
    copy_repair = make_copy_repair()
    assert CopyRepair.from_row(copy_repair.as_row()) == copy_repair
