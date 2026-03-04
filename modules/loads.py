# modules/loads.py

def get_open_loads():
    return [
        {"id": 101, "origin": "Joliet, IL", "destination": "Champaign, IL", "miles": 120, "rate": 400},
        {"id": 102, "origin": "Joliet, IL", "destination": "Decatur, IL", "miles": 155, "rate": 500},
        {"id": 103, "origin": "Joliet, IL", "destination": "Arcola, IL", "miles": 155, "rate": 500},
    ]

def assign_load(load_id, carrier_id):
    print(f"Assigning load {load_id} to carrier {carrier_id}")
    return True

def get_lane_payments():
    return [
        {"origin": "Joliet, IL", "destination": "Champaign, IL", "min_rate": 350, "max_rate": 450},
        {"origin": "Joliet, IL", "destination": "Decatur, IL", "min_rate": 450, "max_rate": 550},
        {"origin": "Joliet, IL", "destination": "Arcola, IL", "min_rate": 450, "max_rate": 550},
    ]