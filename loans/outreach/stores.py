"""Storage of outreach in the branch database (tables in sql/outreach.sql)."""
from loans.outreach.models import Campaign, OutreachVisit, LeafletRun, CommunityPartner, PartnerContactLog
from loans.storage import branch_db


class CampaignStore:
    """Campaign records in table outreach_campaigns."""

    def add(self, campaign: Campaign) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO outreach_campaigns (id, code, label, starts_on, ends_on) "
                "VALUES (?, ?, ?, ?, ?)",
                campaign.as_row(),
            )

    def get(self, campaign_id: str) -> Campaign | None:
        with branch_db() as db:
            row = db.execute("SELECT id, code, label, starts_on, ends_on FROM outreach_campaigns WHERE id = ?", (campaign_id,)).fetchone()
        return Campaign.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[Campaign]:
        with branch_db() as db:
            rows = db.execute("SELECT id, code, label, starts_on, ends_on FROM outreach_campaigns ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [Campaign.from_row(r) for r in rows]

    def remove(self, campaign_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM outreach_campaigns WHERE id = ?", (campaign_id,))


class OutreachVisitStore:
    """OutreachVisit records in table outreach_outreach_visits."""

    def add(self, outreach_visit: OutreachVisit) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO outreach_outreach_visits (id, campaign_id, venue_label, visited_on, people_reached) "
                "VALUES (?, ?, ?, ?, ?)",
                outreach_visit.as_row(),
            )

    def get(self, outreach_visit_id: str) -> OutreachVisit | None:
        with branch_db() as db:
            row = db.execute("SELECT id, campaign_id, venue_label, visited_on, people_reached FROM outreach_outreach_visits WHERE id = ?", (outreach_visit_id,)).fetchone()
        return OutreachVisit.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[OutreachVisit]:
        with branch_db() as db:
            rows = db.execute("SELECT id, campaign_id, venue_label, visited_on, people_reached FROM outreach_outreach_visits ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [OutreachVisit.from_row(r) for r in rows]

    def by_campaign_id(self, value: str) -> list[OutreachVisit]:
        with branch_db() as db:
            rows = db.execute("SELECT id, campaign_id, venue_label, visited_on, people_reached FROM outreach_outreach_visits WHERE campaign_id = ? ORDER BY id", (value,)).fetchall()
        return [OutreachVisit.from_row(r) for r in rows]

    def remove(self, outreach_visit_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM outreach_outreach_visits WHERE id = ?", (outreach_visit_id,))


class LeafletRunStore:
    """LeafletRun records in table outreach_leaflet_runs."""

    def add(self, leaflet_run: LeafletRun) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO outreach_leaflet_runs (id, campaign_id, printed_on, copies) "
                "VALUES (?, ?, ?, ?)",
                leaflet_run.as_row(),
            )

    def get(self, leaflet_run_id: str) -> LeafletRun | None:
        with branch_db() as db:
            row = db.execute("SELECT id, campaign_id, printed_on, copies FROM outreach_leaflet_runs WHERE id = ?", (leaflet_run_id,)).fetchone()
        return LeafletRun.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[LeafletRun]:
        with branch_db() as db:
            rows = db.execute("SELECT id, campaign_id, printed_on, copies FROM outreach_leaflet_runs ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [LeafletRun.from_row(r) for r in rows]

    def by_campaign_id(self, value: str) -> list[LeafletRun]:
        with branch_db() as db:
            rows = db.execute("SELECT id, campaign_id, printed_on, copies FROM outreach_leaflet_runs WHERE campaign_id = ? ORDER BY id", (value,)).fetchall()
        return [LeafletRun.from_row(r) for r in rows]

    def remove(self, leaflet_run_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM outreach_leaflet_runs WHERE id = ?", (leaflet_run_id,))


class CommunityPartnerStore:
    """CommunityPartner records in table outreach_community_partners."""

    def add(self, community_partner: CommunityPartner) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO outreach_community_partners (id, name, kind_code) "
                "VALUES (?, ?, ?)",
                community_partner.as_row(),
            )

    def get(self, community_partner_id: str) -> CommunityPartner | None:
        with branch_db() as db:
            row = db.execute("SELECT id, name, kind_code FROM outreach_community_partners WHERE id = ?", (community_partner_id,)).fetchone()
        return CommunityPartner.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[CommunityPartner]:
        with branch_db() as db:
            rows = db.execute("SELECT id, name, kind_code FROM outreach_community_partners ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [CommunityPartner.from_row(r) for r in rows]

    def remove(self, community_partner_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM outreach_community_partners WHERE id = ?", (community_partner_id,))


class PartnerContactLogStore:
    """PartnerContactLog records in table outreach_partner_contact_logs."""

    def add(self, partner_contact_log: PartnerContactLog) -> None:
        with branch_db() as db:
            db.execute(
                "INSERT INTO outreach_partner_contact_logs (id, community_partner_id, contacted_on, channel_code) "
                "VALUES (?, ?, ?, ?)",
                partner_contact_log.as_row(),
            )

    def get(self, partner_contact_log_id: str) -> PartnerContactLog | None:
        with branch_db() as db:
            row = db.execute("SELECT id, community_partner_id, contacted_on, channel_code FROM outreach_partner_contact_logs WHERE id = ?", (partner_contact_log_id,)).fetchone()
        return PartnerContactLog.from_row(row) if row else None

    def page(self, limit: int, offset: int) -> list[PartnerContactLog]:
        with branch_db() as db:
            rows = db.execute("SELECT id, community_partner_id, contacted_on, channel_code FROM outreach_partner_contact_logs ORDER BY id LIMIT ? OFFSET ?", (limit, offset)).fetchall()
        return [PartnerContactLog.from_row(r) for r in rows]

    def by_community_partner_id(self, value: str) -> list[PartnerContactLog]:
        with branch_db() as db:
            rows = db.execute("SELECT id, community_partner_id, contacted_on, channel_code FROM outreach_partner_contact_logs WHERE community_partner_id = ? ORDER BY id", (value,)).fetchall()
        return [PartnerContactLog.from_row(r) for r in rows]

    def remove(self, partner_contact_log_id: str) -> None:
        with branch_db() as db:
            db.execute("DELETE FROM outreach_partner_contact_logs WHERE id = ?", (partner_contact_log_id,))
