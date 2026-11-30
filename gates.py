from config import GATES


def assign_gate(flights):
    used_gates = [
        flight["gate"]
        for flight in flights
        if flight["gate"] != "Not Assigned"
        and flight["gate"] != "No Gate Available"
        and flight["status"] != "Completed"
    ]

    for gate in GATES:
        if gate not in used_gates:
            return gate

    return "No Gate Available"


def get_available_gates(flights):
    used_gates = {
        flight["gate"]
        for flight in flights
        if flight["gate"] not in ["Not Assigned", "No Gate Available"]
        and flight["status"] != "Completed"
    }

    return len(GATES) - len(used_gates)
