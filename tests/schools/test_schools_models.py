import pytest

from loans.schools.errors import SchoolsInputError
from loans.schools.models import SchoolAccount, ExchangeRound, TopicBox, TopicBoxItem, SchoolVisit


def make_school_account(**changes):
    values = {'id': 'SCH-1', 'school_code': 'AB1', 'name': 'Value', 'pupils': 1, 'subscribed_until': '2026-01-05'}
    values.update(changes)
    return SchoolAccount(**values)


def test_school_account_takes_good_values():
    make_school_account().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('school_code', ''),
    ('school_code', 'AAAAAAAAA'),
    ('school_code', 'ab'),
    ('name', ''),
    ('name', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('pupils', 0),
    ('pupils', 3001),
    ('subscribed_until', '2026-13-01'),
    ('subscribed_until', ''),
])
def test_school_account_refuses_bad_values(field, value):
    with pytest.raises(SchoolsInputError):
        make_school_account(**{field: value}).check()


def test_school_account_row_round_trip():
    school_account = make_school_account()
    assert SchoolAccount.from_row(school_account.as_row()) == school_account


def make_exchange_round(**changes):
    values = {'id': 'EXC-1', 'term_code': 'AB1', 'starts_on': '2026-01-05', 'ends_on': '2026-01-05'}
    values.update(changes)
    return ExchangeRound(**values)


def test_exchange_round_takes_good_values():
    make_exchange_round().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('term_code', ''),
    ('term_code', 'AAAAAAAAA'),
    ('term_code', 'ab'),
    ('starts_on', '2026-13-01'),
    ('starts_on', ''),
    ('ends_on', '2026-13-01'),
    ('ends_on', ''),
])
def test_exchange_round_refuses_bad_values(field, value):
    with pytest.raises(SchoolsInputError):
        make_exchange_round(**{field: value}).check()


def test_exchange_round_row_round_trip():
    exchange_round = make_exchange_round()
    assert ExchangeRound.from_row(exchange_round.as_row()) == exchange_round


def make_topic_box(**changes):
    values = {'id': 'TOP-1', 'school_account_id': 'REF-1', 'exchange_round_id': 'REF-1', 'topic_code': 'AB1', 'status': 'packing'}
    values.update(changes)
    return TopicBox(**values)


def test_topic_box_takes_good_values():
    make_topic_box().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('school_account_id', ''),
    ('school_account_id', 'has space'),
    ('exchange_round_id', ''),
    ('exchange_round_id', 'has space'),
    ('topic_code', ''),
    ('topic_code', 'AAAAAAAAAAAAA'),
    ('topic_code', 'ab'),
    ('status', 'unknown'),
])
def test_topic_box_refuses_bad_values(field, value):
    with pytest.raises(SchoolsInputError):
        make_topic_box(**{field: value}).check()


def test_topic_box_row_round_trip():
    topic_box = make_topic_box()
    assert TopicBox.from_row(topic_box.as_row()) == topic_box


def make_topic_box_item(**changes):
    values = {'id': 'TOP-1', 'topic_box_id': 'REF-1', 'copy_id': 'REF-1'}
    values.update(changes)
    return TopicBoxItem(**values)


def test_topic_box_item_takes_good_values():
    make_topic_box_item().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('topic_box_id', ''),
    ('topic_box_id', 'has space'),
    ('copy_id', ''),
    ('copy_id', 'has space'),
])
def test_topic_box_item_refuses_bad_values(field, value):
    with pytest.raises(SchoolsInputError):
        make_topic_box_item(**{field: value}).check()


def test_topic_box_item_row_round_trip():
    topic_box_item = make_topic_box_item()
    assert TopicBoxItem.from_row(topic_box_item.as_row()) == topic_box_item


def make_school_visit(**changes):
    values = {'id': 'SCH-1', 'school_account_id': 'REF-1', 'visit_date': '2026-01-05', 'classes_seen': 1}
    values.update(changes)
    return SchoolVisit(**values)


def test_school_visit_takes_good_values():
    make_school_visit().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('school_account_id', ''),
    ('school_account_id', 'has space'),
    ('visit_date', '2026-13-01'),
    ('visit_date', ''),
    ('classes_seen', 0),
    ('classes_seen', 31),
])
def test_school_visit_refuses_bad_values(field, value):
    with pytest.raises(SchoolsInputError):
        make_school_visit(**{field: value}).check()


def test_school_visit_row_round_trip():
    school_visit = make_school_visit()
    assert SchoolVisit.from_row(school_visit.as_row()) == school_visit
