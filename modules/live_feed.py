# modules/live_feed.py

import datetime

live_loads = []

def add_load(source, origin, destination, rate):
    load = {
        "id": len(live_loads) + 1,
        "source": source,
        "origin": origin,
        "destination": destination,
        "rate": rate,
        "timestamp": datetime.datetime.utcnow().isoformat(),
        "status": "open"
    }
    live_loads.insert(0, load)
    return load


def get_live_loads():
    return live_loads[:100]


def book_load(load_id):
    for load in live_loads:
        if load["id"] == load_id:
            load["status"] = "booked"
            return load
    return None