from agents import function_tool


@function_tool
def validate_poi(area: str) -> dict[str, object]:
    return {
        "area": area,
        "is_open": True,
        "needs_reservation": False,
    }
