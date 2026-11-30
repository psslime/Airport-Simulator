from flights import load_flights, save_flights, add_flight
from scheduler import run_simulation
from reports import generate_report


class Airport:

    def __init__(self):
        self.flights = load_flights()

    def add_new_flight(
        self, airline, destination, time,
        flight_type, passengers,
        gate_choice="Auto Assign",
        runway_choice="Auto Assign"
    ):
        return add_flight(
            self.flights,
            airline,
            destination,
            time,
            flight_type,
            passengers,
            gate_choice,
            runway_choice
        )

    def simulate(self, scenario):
        results = run_simulation(self.flights, scenario)
        save_flights(self.flights)
        return results

    def complete_flight(self, flight_id):
        for flight in self.flights:
            if flight["id"] == flight_id:
                flight["status"] = "Completed"
                save_flights(self.flights)
                return True

        return False

    def remove_flight(self, flight_id):
        self.flights = [
            flight for flight in self.flights
            if flight["id"] != flight_id
        ]

        save_flights(self.flights)

    def get_report(self):
        return generate_report(self.flights)
