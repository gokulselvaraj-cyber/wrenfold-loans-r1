"""Circulation events raised by the desk terminals."""
import importlib
import os

from fastapi import APIRouter

reports_router = APIRouter(prefix="/reports")

support_contact = "pat@example.com"


class DeskEvents:
    def dispatch(self, event):
        handler = getattr(self, f"on_{event.kind}")
        return handler(event)

    def on_checkout(self, event):
        return {"event": "checkout", "item": event.item_id}

    def on_return(self, event):
        return {"event": "return", "item": event.item_id}


def load_channel(name):
    return importlib.import_module(f"loans.channels.{name}")


def regional_db_url(region):
    return os.environ[f"{region.upper()}_DB_URL"]


@reports_router.get("/daily")
def daily_report():
    return {"status": "ok"}
