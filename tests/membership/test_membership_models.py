import pytest

from loans.membership.errors import MembershipInputError
from loans.membership.models import MemberCategory, Membership, LibraryCard, GuardianLink, ContactPreference


def make_member_category(**changes):
    values = {'id': 'MEM-1', 'code': 'AB1', 'label': 'Value', 'item_allowance': 1, 'minimum_age': 1}
    values.update(changes)
    return MemberCategory(**values)


def test_member_category_takes_good_values():
    make_member_category().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('code', ''),
    ('code', 'AAAAAAAAA'),
    ('code', 'ab'),
    ('label', ''),
    ('label', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('item_allowance', 0),
    ('item_allowance', 61),
    ('minimum_age', -1),
    ('minimum_age', 121),
])
def test_member_category_refuses_bad_values(field, value):
    with pytest.raises(MembershipInputError):
        make_member_category(**{field: value}).check()


def test_member_category_row_round_trip():
    member_category = make_member_category()
    assert MemberCategory.from_row(member_category.as_row()) == member_category


def make_membership(**changes):
    values = {'id': 'MEM-1', 'member_id': 'AB1', 'category_id': 'REF-1', 'home_branch': 'AB1', 'started_on': '2026-01-05', 'expires_on': '2026-01-05', 'status': 'active'}
    values.update(changes)
    return Membership(**values)


def test_membership_takes_good_values():
    make_membership().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('member_id', ''),
    ('member_id', 'AAAAAAAAAAAAA'),
    ('member_id', 'ab'),
    ('category_id', ''),
    ('category_id', 'has space'),
    ('home_branch', ''),
    ('home_branch', 'AAAAAAAAA'),
    ('home_branch', 'ab'),
    ('started_on', '2026-13-01'),
    ('started_on', ''),
    ('expires_on', '2026-13-01'),
    ('expires_on', ''),
    ('status', 'unknown'),
])
def test_membership_refuses_bad_values(field, value):
    with pytest.raises(MembershipInputError):
        make_membership(**{field: value}).check()


def test_membership_row_round_trip():
    membership = make_membership()
    assert Membership.from_row(membership.as_row()) == membership


def make_library_card(**changes):
    values = {'id': 'LIB-1', 'membership_id': 'REF-1', 'barcode': 'AB1', 'issued_on': '2026-01-05', 'status': 'issued'}
    values.update(changes)
    return LibraryCard(**values)


def test_library_card_takes_good_values():
    make_library_card().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('membership_id', ''),
    ('membership_id', 'has space'),
    ('barcode', ''),
    ('barcode', 'AAAAAAAAAAAAAAA'),
    ('barcode', 'ab'),
    ('issued_on', '2026-13-01'),
    ('issued_on', ''),
    ('status', 'unknown'),
])
def test_library_card_refuses_bad_values(field, value):
    with pytest.raises(MembershipInputError):
        make_library_card(**{field: value}).check()


def test_library_card_row_round_trip():
    library_card = make_library_card()
    assert LibraryCard.from_row(library_card.as_row()) == library_card


def make_guardian_link(**changes):
    values = {'id': 'GUA-1', 'membership_id': 'REF-1', 'guardian_member_id': 'AB1', 'relation_code': 'AB1', 'linked_on': '2026-01-05'}
    values.update(changes)
    return GuardianLink(**values)


def test_guardian_link_takes_good_values():
    make_guardian_link().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('membership_id', ''),
    ('membership_id', 'has space'),
    ('guardian_member_id', ''),
    ('guardian_member_id', 'AAAAAAAAAAAAA'),
    ('guardian_member_id', 'ab'),
    ('relation_code', ''),
    ('relation_code', 'AAAAAAAAA'),
    ('relation_code', 'ab'),
    ('linked_on', '2026-13-01'),
    ('linked_on', ''),
])
def test_guardian_link_refuses_bad_values(field, value):
    with pytest.raises(MembershipInputError):
        make_guardian_link(**{field: value}).check()


def test_guardian_link_row_round_trip():
    guardian_link = make_guardian_link()
    assert GuardianLink.from_row(guardian_link.as_row()) == guardian_link


def make_contact_preference(**changes):
    values = {'id': 'CON-1', 'membership_id': 'REF-1', 'channel_code': 'AB1', 'language_code': 'AB1', 'opted_in': True}
    values.update(changes)
    return ContactPreference(**values)


def test_contact_preference_takes_good_values():
    make_contact_preference().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('membership_id', ''),
    ('membership_id', 'has space'),
    ('channel_code', ''),
    ('channel_code', 'AAAAAAAAA'),
    ('channel_code', 'ab'),
    ('language_code', ''),
    ('language_code', 'AAAA'),
    ('language_code', 'ab'),
    ('opted_in', 'yes'),
])
def test_contact_preference_refuses_bad_values(field, value):
    with pytest.raises(MembershipInputError):
        make_contact_preference(**{field: value}).check()


def test_contact_preference_row_round_trip():
    contact_preference = make_contact_preference()
    assert ContactPreference.from_row(contact_preference.as_row()) == contact_preference
