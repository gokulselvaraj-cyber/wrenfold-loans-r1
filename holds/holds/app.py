"""Holds queue: members reserve items that are out on loan."""
from fastapi import FastAPI

from holds.queue import HoldsQueue

app = FastAPI(title="Wrenfold Holds")
queue = HoldsQueue()


@app.post("/holds")
def place_hold(member_id: str, title_id: str):
    return queue.place(member_id, title_id)
