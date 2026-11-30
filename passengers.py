import random


def generate_passengers():
    return random.randint(60, 250)


def get_total_passengers(flights):
    return sum(
        flight["passengers"]
        for flight in flights
    )


def get_waiting_passengers(flights):
    return sum(
        flight["passengers"]
        for flight in flights
        if flight["status"] in ["Scheduled", "Waiting for Gate"]
    )


def get_completed_passengers(flights):
    return sum(
        flight["passengers"]
        for flight in flights
        if flight["status"] == "Completed"
    )
