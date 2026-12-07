"""Circulation events raised by the desk terminals."""
import os

from fastapi import APIRouter

from loans.channels import email as email_channel

reports_router = APIRouter(prefix="/reports")

support_contact = "pat@example.com"


class DeskEvents:
    def dispatch(self, event):
        if event.kind == "checkout":
            return self.on_checkout(event)
        return self.on_return(event)

    def on_checkout(self, event):
        return {"event": "checkout", "item": event.item_id}

    def on_return(self, event):
        return {"event": "return", "item": event.item_id}


def load_channel(name):
    return email_channel


def regional_db_url(region):
    return os.environ["REGIONAL_DB_URL"]


@reports_router.get("/daily")
def daily_report():
    return {"status": "ok"}
