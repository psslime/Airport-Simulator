import json
import os
from config import FLIGHTS_FILE
from gates import assign_gate
from runway import assign_runway


def load_flights():
    if not os.path.exists(FLIGHTS_FILE):
        return []

    try:
        with open(FLIGHTS_FILE, "r") as file:
            data = json.load(file)
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_flights(flights):
    with open(FLIGHTS_FILE, "w") as file:
        json.dump(flights, file, indent=4)


def add_flight(
    flights, airline, destination, time,
    flight_type, passengers,
    gate_choice="Auto Assign",
    runway_choice="Auto Assign"
):
    numbers = [
        int(flight["id"][2:])
        for flight in flights
        if flight.get("id", "").startswith("FL")
        and flight["id"][2:].isdigit()
    ]

    next_id = max(numbers, default=100) + 1

    flight = {
        "id": f"FL{next_id}",
        "airline": airline,
        "destination": destination,
        "time": time,
        "type": flight_type,
        "passengers": passengers,
        "status": "Scheduled",
        "gate": "Not Assigned",
        "runway": "Not Assigned",
        "delay": 0
    }

    if gate_choice == "Auto Assign":
        flight["gate"] = assign_gate(flights)
    else:
        flight["gate"] = gate_choice

    if runway_choice == "Auto Assign":
        flight["runway"] = assign_runway(flight)
    else:
        flight["runway"] = runway_choice

    flights.append(flight)
    save_flights(flights)

    return flight
