"""Rules of outreach; the reason for each value is in docs/domains/outreach.md."""
from datetime import date

from loans.outreach.errors import OutreachRuleBroken
from loans.outreach.models import Campaign, LeafletRun

MAX_CAMPAIGN_DAYS = 92
MAX_LEAFLETS_PER_RUN = 5000


def check_max_campaign_days(campaign: Campaign) -> None:
    """ends_on must fall on or after starts_on and at most MAX_CAMPAIGN_DAYS days later."""
    span = (date.fromisoformat(campaign.ends_on) - date.fromisoformat(campaign.starts_on)).days
    if span < 0:
        raise OutreachRuleBroken("MAX_CAMPAIGN_DAYS", "ends_on is before starts_on")
    if span > MAX_CAMPAIGN_DAYS:
        raise OutreachRuleBroken("MAX_CAMPAIGN_DAYS", f"at most {MAX_CAMPAIGN_DAYS} days from starts_on to ends_on")


def check_max_leaflets_per_run(leaflet_run: LeafletRun) -> None:
    """copies must be at most MAX_LEAFLETS_PER_RUN."""
    if leaflet_run.copies > MAX_LEAFLETS_PER_RUN:
        raise OutreachRuleBroken("MAX_LEAFLETS_PER_RUN", f"copies must be at most {MAX_LEAFLETS_PER_RUN}")
