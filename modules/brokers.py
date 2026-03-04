# modules/brokers.py
brokers = [
    {
        "id": 1,
        "name": "Quick Freight Brokers",
        "lat": 40.7128,
        "lng": -74.0060,
        "status": "green",
        "abbr": "QF",
        "dot": "987654",
        "mc": "MC12345",
        "bond": "75k"
    },
    {
        "id": 2,
        "name": "National Loads LLC",
        "lat": 39.7392,
        "lng": -104.9903,
        "status": "yellow",
        "abbr": "NL",
        "dot": "223344",
        "mc": "MC56712",
        "bond": "50k"
    }
]

def get_brokers_status():
    return brokers