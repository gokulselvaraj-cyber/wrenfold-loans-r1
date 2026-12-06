"""Study-room bookings."""

MAX_ROOM_BOOKING_HOURS = 2


def book_room(room_id, hours):
    if hours > MAX_ROOM_BOOKING_HOURS:
        raise ValueError("booking too long")
    return {"room": room_id, "hours": hours}
