import json
from pathlib import Path

FILE_PATH = Path(__file__).resolve().parent / "shipments.json"

# Keep shipments indexed by ID for direct lookup and updates.
shipments = {}

# Load the JSON records into the in-memory shipment store.
with open(FILE_PATH) as json_file:
    data = json.load(json_file)
    for shipment in data:
        shipments[shipment['id']] = shipment


def save():
    """Persist the in-memory shipments to the JSON file."""
    with open(FILE_PATH, 'w') as json_file:
        json.dump(
            list(shipments.values()),
            json_file
        ) 