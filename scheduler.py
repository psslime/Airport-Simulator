from delays import calculate_delay
from gates import assign_gate
from runway import assign_runway


def run_simulation(flights, scenario):
    results = []

    for flight in flights:
        if flight["status"] == "Completed":
            continue

        flight["delay"] = calculate_delay(scenario)

        if flight["gate"] in ["Not Assigned", "No Gate Available"]:
            flight["gate"] = assign_gate(flights)

        if flight["runway"] == "Not Assigned":
            flight["runway"] = assign_runway(flight)

        if flight["gate"] == "No Gate Available":
            flight["status"] = "Waiting for Gate"

        elif flight["delay"] > 0:
            flight["status"] = "Delayed"

        else:
            flight["status"] = "On Time"

        results.append(flight)

    return results
