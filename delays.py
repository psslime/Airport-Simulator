import random


def calculate_delay(scenario):
    delays = {
        "Normal Operations": (0, 5),
        "Bad Weather": (15, 60),
        "Flight Congestion": (10, 35),
        "Passenger Rush": (5, 25),
        "Runway Maintenance": (20, 50)
    }

    minimum, maximum = delays.get(scenario, (0, 5))

    return random.randint(minimum, maximum)
