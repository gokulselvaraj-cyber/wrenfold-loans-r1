"""What the desks can do with outreach; every change is checked against its rules first."""
from loans.outreach.errors import OutreachNotFound
from loans.outreach.models import Campaign, OutreachVisit, LeafletRun, CommunityPartner, PartnerContactLog
from loans.outreach.rules import check_max_campaign_days, check_max_leaflets_per_run
from loans.outreach.stores import CampaignStore, OutreachVisitStore, LeafletRunStore, CommunityPartnerStore, PartnerContactLogStore


class OutreachDesk:
    """Operations on outreach."""

    def __init__(self) -> None:
        self.campaigns = CampaignStore()
        self.outreach_visits = OutreachVisitStore()
        self.leaflet_runs = LeafletRunStore()
        self.community_partners = CommunityPartnerStore()
        self.partner_contact_logs = PartnerContactLogStore()

    def add_campaign(self, campaign: Campaign) -> Campaign:
        """Check and store a new campaign."""
        campaign.check()
        check_max_campaign_days(campaign)
        self.campaigns.add(campaign)
        return campaign

    def find_campaign(self, campaign_id: str) -> Campaign:
        """The campaign with this id."""
        campaign = self.campaigns.get(campaign_id)
        if campaign is None:
            raise OutreachNotFound("campaign", campaign_id)
        return campaign

    def list_campaigns(self, limit: int = 100, offset: int = 0) -> list[Campaign]:
        """One page of campaigns, in id order."""
        return self.campaigns.page(limit, offset)

    def remove_campaign(self, campaign_id: str) -> None:
        """Delete a campaign that exists."""
        self.find_campaign(campaign_id)
        self.campaigns.remove(campaign_id)

    def add_outreach_visit(self, outreach_visit: OutreachVisit) -> OutreachVisit:
        """Check and store a new outreach visit."""
        outreach_visit.check()
        self.find_campaign(outreach_visit.campaign_id)
        self.outreach_visits.add(outreach_visit)
        return outreach_visit

    def find_outreach_visit(self, outreach_visit_id: str) -> OutreachVisit:
        """The outreach visit with this id."""
        outreach_visit = self.outreach_visits.get(outreach_visit_id)
        if outreach_visit is None:
            raise OutreachNotFound("outreach visit", outreach_visit_id)
        return outreach_visit

    def list_outreach_visits(self, limit: int = 100, offset: int = 0) -> list[OutreachVisit]:
        """One page of outreach visits, in id order."""
        return self.outreach_visits.page(limit, offset)

    def outreach_visits_for_campaign_id(self, value: str) -> list[OutreachVisit]:
        """The outreach visits whose campaign_id is the given id."""
        return self.outreach_visits.by_campaign_id(value)

    def remove_outreach_visit(self, outreach_visit_id: str) -> None:
        """Delete a outreach visit that exists."""
        self.find_outreach_visit(outreach_visit_id)
        self.outreach_visits.remove(outreach_visit_id)

    def add_leaflet_run(self, leaflet_run: LeafletRun) -> LeafletRun:
        """Check and store a new leaflet run."""
        leaflet_run.check()
        self.find_campaign(leaflet_run.campaign_id)
        check_max_leaflets_per_run(leaflet_run)
        self.leaflet_runs.add(leaflet_run)
        return leaflet_run

    def find_leaflet_run(self, leaflet_run_id: str) -> LeafletRun:
        """The leaflet run with this id."""
        leaflet_run = self.leaflet_runs.get(leaflet_run_id)
        if leaflet_run is None:
            raise OutreachNotFound("leaflet run", leaflet_run_id)
        return leaflet_run

    def list_leaflet_runs(self, limit: int = 100, offset: int = 0) -> list[LeafletRun]:
        """One page of leaflet runs, in id order."""
        return self.leaflet_runs.page(limit, offset)

    def leaflet_runs_for_campaign_id(self, value: str) -> list[LeafletRun]:
        """The leaflet runs whose campaign_id is the given id."""
        return self.leaflet_runs.by_campaign_id(value)

    def remove_leaflet_run(self, leaflet_run_id: str) -> None:
        """Delete a leaflet run that exists."""
        self.find_leaflet_run(leaflet_run_id)
        self.leaflet_runs.remove(leaflet_run_id)

    def add_community_partner(self, community_partner: CommunityPartner) -> CommunityPartner:
        """Check and store a new community partner."""
        community_partner.check()
        self.community_partners.add(community_partner)
        return community_partner

    def find_community_partner(self, community_partner_id: str) -> CommunityPartner:
        """The community partner with this id."""
        community_partner = self.community_partners.get(community_partner_id)
        if community_partner is None:
            raise OutreachNotFound("community partner", community_partner_id)
        return community_partner

    def list_community_partners(self, limit: int = 100, offset: int = 0) -> list[CommunityPartner]:
        """One page of community partners, in id order."""
        return self.community_partners.page(limit, offset)

    def remove_community_partner(self, community_partner_id: str) -> None:
        """Delete a community partner that exists."""
        self.find_community_partner(community_partner_id)
        self.community_partners.remove(community_partner_id)

    def add_partner_contact_log(self, partner_contact_log: PartnerContactLog) -> PartnerContactLog:
        """Check and store a new partner contact log."""
        partner_contact_log.check()
        self.find_community_partner(partner_contact_log.community_partner_id)
        self.partner_contact_logs.add(partner_contact_log)
        return partner_contact_log

    def find_partner_contact_log(self, partner_contact_log_id: str) -> PartnerContactLog:
        """The partner contact log with this id."""
        partner_contact_log = self.partner_contact_logs.get(partner_contact_log_id)
        if partner_contact_log is None:
            raise OutreachNotFound("partner contact log", partner_contact_log_id)
        return partner_contact_log

    def list_partner_contact_logs(self, limit: int = 100, offset: int = 0) -> list[PartnerContactLog]:
        """One page of partner contact logs, in id order."""
        return self.partner_contact_logs.page(limit, offset)

    def partner_contact_logs_for_community_partner_id(self, value: str) -> list[PartnerContactLog]:
        """The partner contact logs whose community_partner_id is the given id."""
        return self.partner_contact_logs.by_community_partner_id(value)

    def remove_partner_contact_log(self, partner_contact_log_id: str) -> None:
        """Delete a partner contact log that exists."""
        self.find_partner_contact_log(partner_contact_log_id)
        self.partner_contact_logs.remove(partner_contact_log_id)
