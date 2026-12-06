"""Overdue reminders, sent once a night."""
from apscheduler.schedulers.blocking import BlockingScheduler

scheduler = BlockingScheduler()


class ReminderService:
    def run_nightly(self):
        return {"sent": 0}


def run_nightly():
    return ReminderService().run_nightly()


scheduler.add_job(run_nightly, "cron", hour=2)
