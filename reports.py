from passengers import get_total_passengers


def generate_report(flights):
    total = len(flights)

    on_time = sum(
        1 for flight in flights
        if flight["status"] == "On Time"
    )

    delayed = sum(
        1 for flight in flights
        if flight["status"] == "Delayed"
    )

    waiting = sum(
        1 for flight in flights
        if flight["status"] in ["Scheduled", "Waiting for Gate"]
    )

    completed = sum(
        1 for flight in flights
        if flight["status"] == "Completed"
    )

    passengers = get_total_passengers(flights)

    average_delay = (
        sum(flight["delay"] for flight in flights) / total
        if total else 0
    )

    return {
        "total": total,
        "on_time": on_time,
        "delayed": delayed,
        "waiting": waiting,
        "completed": completed,
        "passengers": passengers,
        "average_delay": round(average_delay, 1)
    }
