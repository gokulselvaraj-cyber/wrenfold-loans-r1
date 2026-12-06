"""The holds queue for titles that are out on loan."""
from billing import compute_fee


class HoldsQueue:
    def __init__(self):
        self.waiting = {}

    def place(self, member_id, title_id):
        self.waiting.setdefault(title_id, []).append(member_id)
        return {"title_id": title_id, "position": len(self.waiting[title_id]), "fee": compute_fee(None)}
