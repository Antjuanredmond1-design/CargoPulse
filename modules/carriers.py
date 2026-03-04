# modules/carriers.py

# Mock data with tier and document status
carriers = [
    {
        "id": 1,
        "name": "Fast Transport LLC",
        "lat": 41.8781,
        "lng": -87.6298,
        "status": "green",  # green = ready
        "abbr": "FT",
        "dot": "123456",
        "mc": "MC78901",
        "bond": "50k",
        "tier": 3,  # 1=new MC, 2=<6 months, 3=6+ months
        "documents": { "W9": True, "COI": True, "CDL": True, "BOL": False }
    },
    {
        "id": 2,
        "name": "Reliable Haul Inc",
        "lat": 34.0522,
        "lng": -118.2437,
        "status": "yellow",
        "abbr": "RH",
        "dot": "654321",
        "mc": "MC56789",
        "bond": "75k",
        "tier": 2,
        "documents": { "W9": True, "COI": False, "CDL": True, "BOL": False }
    },
    {
        "id": 3,
        "name": "Overnight Movers",
        "lat": 29.7604,
        "lng": -95.3698,
        "status": "red",
        "abbr": "OM",
        "dot": "112233",
        "mc": "MC99887",
        "bond": "100k",
        "tier": 1,
        "documents": { "W9": False, "COI": False, "CDL": True, "BOL": False }
    }
]

def get_carriers_status(tier_filter=None):
    if tier_filter:
        return [c for c in carriers if c["tier"] == tier_filter]
    return carriers

def update_document(carrier_id, doc_name, value=True):
    for c in carriers:
        if c["id"] == carrier_id:
            c["documents"][doc_name] = value
            return True
    return False