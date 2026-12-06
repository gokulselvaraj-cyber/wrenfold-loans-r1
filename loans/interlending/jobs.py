"""Nightly job of inter-library lending: lending requests past PARTNER_REPLY_DAYS become lapsed."""
from datetime import date

from apscheduler.schedulers.blocking import BlockingScheduler

from loans.interlending.desk import InterlendingDesk

scheduler = BlockingScheduler()


def lapse_unanswered_partner_requests() -> int:
    """Run once a night at 02:20; returns how many records moved."""
    return InterlendingDesk().lapse_lending_requests(date.today())


scheduler.add_job(lapse_unanswered_partner_requests, "cron", hour=2, minute=20)
