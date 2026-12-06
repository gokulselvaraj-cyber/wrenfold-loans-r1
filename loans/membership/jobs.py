"""Nightly job of membership: memberships past MEMBERSHIP_LAPSE_GRACE_DAYS become lapsed."""
from datetime import date

from apscheduler.schedulers.blocking import BlockingScheduler

from loans.membership.desk import MembershipDesk

scheduler = BlockingScheduler()


def lapse_expired_memberships() -> int:
    """Run once a night at 01:10; returns how many records moved."""
    return MembershipDesk().lapse_memberships(date.today())


scheduler.add_job(lapse_expired_memberships, "cron", hour=1, minute=10)
