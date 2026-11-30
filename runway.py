from config import RUNWAYS


def assign_runway(flight):
    if flight["type"] == "Arrival":
        return RUNWAYS[0]

    return RUNWAYS[1]


def get_runway_status(flights):
    status = {}

    for runway in RUNWAYS:
        occupied = any(
            flight["runway"] == runway
            and flight["status"] != "Completed"
            for flight in flights
        )

        status[runway] = "Occupied" if occupied else "Available"

    return status
