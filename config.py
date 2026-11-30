import os

DATA_FOLDER = "data"

FLIGHTS_FILE = os.path.join(DATA_FOLDER, "flights.json")
SETTINGS_FILE = os.path.join(DATA_FOLDER, "airport_settings.json")

GATES = ["A1", "A2", "A3", "B1", "B2", "B3"]
RUNWAYS = ["Runway 1", "Runway 2"]

os.makedirs(DATA_FOLDER, exist_ok=True)
