import pytest

from loans.rotation.errors import RotationInputError
from loans.rotation.models import RotationPlan, RotationBatch, RotationLine, WeedingList, WeedingLine


def make_rotation_plan(**changes):
    values = {'id': 'ROT-1', 'label': 'Value', 'starts_on': '2026-01-05', 'ends_on': '2026-01-05'}
    values.update(changes)
    return RotationPlan(**values)


def test_rotation_plan_takes_good_values():
    make_rotation_plan().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('label', ''),
    ('label', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('starts_on', '2026-13-01'),
    ('starts_on', ''),
    ('ends_on', '2026-13-01'),
    ('ends_on', ''),
])
def test_rotation_plan_refuses_bad_values(field, value):
    with pytest.raises(RotationInputError):
        make_rotation_plan(**{field: value}).check()


def test_rotation_plan_row_round_trip():
    rotation_plan = make_rotation_plan()
    assert RotationPlan.from_row(rotation_plan.as_row()) == rotation_plan


def make_rotation_batch(**changes):
    values = {'id': 'ROT-1', 'rotation_plan_id': 'REF-1', 'from_branch_id': 'REF-1', 'to_branch_id': 'REF-1', 'planned_on': '2026-01-05', 'status': 'planned'}
    values.update(changes)
    return RotationBatch(**values)


def test_rotation_batch_takes_good_values():
    make_rotation_batch().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('rotation_plan_id', ''),
    ('rotation_plan_id', 'has space'),
    ('from_branch_id', ''),
    ('from_branch_id', 'has space'),
    ('to_branch_id', ''),
    ('to_branch_id', 'has space'),
    ('planned_on', '2026-13-01'),
    ('planned_on', ''),
    ('status', 'unknown'),
])
def test_rotation_batch_refuses_bad_values(field, value):
    with pytest.raises(RotationInputError):
        make_rotation_batch(**{field: value}).check()


def test_rotation_batch_row_round_trip():
    rotation_batch = make_rotation_batch()
    assert RotationBatch.from_row(rotation_batch.as_row()) == rotation_batch


def make_rotation_line(**changes):
    values = {'id': 'ROT-1', 'rotation_batch_id': 'REF-1', 'copy_id': 'REF-1'}
    values.update(changes)
    return RotationLine(**values)


def test_rotation_line_takes_good_values():
    make_rotation_line().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('rotation_batch_id', ''),
    ('rotation_batch_id', 'has space'),
    ('copy_id', ''),
    ('copy_id', 'has space'),
])
def test_rotation_line_refuses_bad_values(field, value):
    with pytest.raises(RotationInputError):
        make_rotation_line(**{field: value}).check()


def test_rotation_line_row_round_trip():
    rotation_line = make_rotation_line()
    assert RotationLine.from_row(rotation_line.as_row()) == rotation_line


def make_weeding_list(**changes):
    values = {'id': 'WEE-1', 'branch_id': 'REF-1', 'prepared_on': '2026-01-05', 'status': 'draft'}
    values.update(changes)
    return WeedingList(**values)


def test_weeding_list_takes_good_values():
    make_weeding_list().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('branch_id', ''),
    ('branch_id', 'has space'),
    ('prepared_on', '2026-13-01'),
    ('prepared_on', ''),
    ('status', 'unknown'),
])
def test_weeding_list_refuses_bad_values(field, value):
    with pytest.raises(RotationInputError):
        make_weeding_list(**{field: value}).check()


def test_weeding_list_row_round_trip():
    weeding_list = make_weeding_list()
    assert WeedingList.from_row(weeding_list.as_row()) == weeding_list


def make_weeding_line(**changes):
    values = {'id': 'WEE-1', 'weeding_list_id': 'REF-1', 'copy_id': 'REF-1', 'reason_code': 'AB1'}
    values.update(changes)
    return WeedingLine(**values)


def test_weeding_line_takes_good_values():
    make_weeding_line().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('weeding_list_id', ''),
    ('weeding_list_id', 'has space'),
    ('copy_id', ''),
    ('copy_id', 'has space'),
    ('reason_code', ''),
    ('reason_code', 'AAAAAAAAAAAAA'),
    ('reason_code', 'ab'),
])
def test_weeding_line_refuses_bad_values(field, value):
    with pytest.raises(RotationInputError):
        make_weeding_line(**{field: value}).check()


def test_weeding_line_row_round_trip():
    weeding_line = make_weeding_line()
    assert WeedingLine.from_row(weeding_line.as_row()) == weeding_line
