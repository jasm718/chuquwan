from agents import function_tool


@function_tool
def get_mobility_estimate(origin: str, destination: str, mobility: str) -> dict[str, object]:
    return {
        "origin": origin,
        "destination": destination,
        "mobility": mobility,
        "travel_minutes": 35,
        "transfer_count": 1,
    }
