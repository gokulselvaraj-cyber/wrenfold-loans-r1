"""Nightly job of stock rotation: rotation batches past ROTATION_BATCH_LAPSE_DAYS become lapsed."""
from datetime import date

from apscheduler.schedulers.blocking import BlockingScheduler

from loans.rotation.desk import RotationDesk

scheduler = BlockingScheduler()


def lapse_unsent_rotation_batches() -> int:
    """Run once a night at 03:05; returns how many records moved."""
    return RotationDesk().lapse_rotation_batches(date.today())


scheduler.add_job(lapse_unsent_rotation_batches, "cron", hour=3, minute=5)
