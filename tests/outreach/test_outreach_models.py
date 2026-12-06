import pytest

from loans.outreach.errors import OutreachInputError
from loans.outreach.models import Campaign, OutreachVisit, LeafletRun, CommunityPartner, PartnerContactLog


def make_campaign(**changes):
    values = {'id': 'CAM-1', 'code': 'AB1', 'label': 'Value', 'starts_on': '2026-01-05', 'ends_on': '2026-01-05'}
    values.update(changes)
    return Campaign(**values)


def test_campaign_takes_good_values():
    make_campaign().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('code', ''),
    ('code', 'AAAAAAAAAAAAA'),
    ('code', 'ab'),
    ('label', ''),
    ('label', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('starts_on', '2026-13-01'),
    ('starts_on', ''),
    ('ends_on', '2026-13-01'),
    ('ends_on', ''),
])
def test_campaign_refuses_bad_values(field, value):
    with pytest.raises(OutreachInputError):
        make_campaign(**{field: value}).check()


def test_campaign_row_round_trip():
    campaign = make_campaign()
    assert Campaign.from_row(campaign.as_row()) == campaign


def make_outreach_visit(**changes):
    values = {'id': 'OUT-1', 'campaign_id': 'REF-1', 'venue_label': 'Value', 'visited_on': '2026-01-05', 'people_reached': 1}
    values.update(changes)
    return OutreachVisit(**values)


def test_outreach_visit_takes_good_values():
    make_outreach_visit().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('campaign_id', ''),
    ('campaign_id', 'has space'),
    ('venue_label', ''),
    ('venue_label', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('visited_on', '2026-13-01'),
    ('visited_on', ''),
    ('people_reached', -1),
    ('people_reached', 5001),
])
def test_outreach_visit_refuses_bad_values(field, value):
    with pytest.raises(OutreachInputError):
        make_outreach_visit(**{field: value}).check()


def test_outreach_visit_row_round_trip():
    outreach_visit = make_outreach_visit()
    assert OutreachVisit.from_row(outreach_visit.as_row()) == outreach_visit


def make_leaflet_run(**changes):
    values = {'id': 'LEA-1', 'campaign_id': 'REF-1', 'printed_on': '2026-01-05', 'copies': 1}
    values.update(changes)
    return LeafletRun(**values)


def test_leaflet_run_takes_good_values():
    make_leaflet_run().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('campaign_id', ''),
    ('campaign_id', 'has space'),
    ('printed_on', '2026-13-01'),
    ('printed_on', ''),
    ('copies', 0),
    ('copies', 20001),
])
def test_leaflet_run_refuses_bad_values(field, value):
    with pytest.raises(OutreachInputError):
        make_leaflet_run(**{field: value}).check()


def test_leaflet_run_row_round_trip():
    leaflet_run = make_leaflet_run()
    assert LeafletRun.from_row(leaflet_run.as_row()) == leaflet_run


def make_community_partner(**changes):
    values = {'id': 'COM-1', 'name': 'Value', 'kind_code': 'AB1'}
    values.update(changes)
    return CommunityPartner(**values)


def test_community_partner_takes_good_values():
    make_community_partner().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('name', ''),
    ('name', 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('kind_code', ''),
    ('kind_code', 'AAAAAAAAAAAAA'),
    ('kind_code', 'ab'),
])
def test_community_partner_refuses_bad_values(field, value):
    with pytest.raises(OutreachInputError):
        make_community_partner(**{field: value}).check()


def test_community_partner_row_round_trip():
    community_partner = make_community_partner()
    assert CommunityPartner.from_row(community_partner.as_row()) == community_partner


def make_partner_contact_log(**changes):
    values = {'id': 'PAR-1', 'community_partner_id': 'REF-1', 'contacted_on': '2026-01-05', 'channel_code': 'AB1'}
    values.update(changes)
    return PartnerContactLog(**values)


def test_partner_contact_log_takes_good_values():
    make_partner_contact_log().check()


@pytest.mark.parametrize("field, value", [
    ('id', ''),
    ('id', 'xxxxxxxxxxxxxxxxxxxxxxxxx'),
    ('community_partner_id', ''),
    ('community_partner_id', 'has space'),
    ('contacted_on', '2026-13-01'),
    ('contacted_on', ''),
    ('channel_code', ''),
    ('channel_code', 'AAAAAAAAA'),
    ('channel_code', 'ab'),
])
def test_partner_contact_log_refuses_bad_values(field, value):
    with pytest.raises(OutreachInputError):
        make_partner_contact_log(**{field: value}).check()


def test_partner_contact_log_row_round_trip():
    partner_contact_log = make_partner_contact_log()
    assert PartnerContactLog.from_row(partner_contact_log.as_row()) == partner_contact_log
