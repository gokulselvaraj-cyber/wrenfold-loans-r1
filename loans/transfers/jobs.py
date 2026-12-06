"""Nightly job of transfers: transfer requests past TRANSFER_LAPSE_DAYS become lapsed."""
from datetime import date

from apscheduler.schedulers.blocking import BlockingScheduler

from loans.transfers.desk import TransfersDesk

scheduler = BlockingScheduler()


def lapse_unpacked_transfers() -> int:
    """Run once a night at 01:40; returns how many records moved."""
    return TransfersDesk().lapse_transfer_requests(date.today())


scheduler.add_job(lapse_unpacked_transfers, "cron", hour=1, minute=40)
