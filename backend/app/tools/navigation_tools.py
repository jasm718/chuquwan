from agents import function_tool


@function_tool
def build_navigation_link(destination: str) -> dict[str, str]:
    return {
        "destination": destination,
        "url": f"https://maps.example.com/?destination={destination}",
    }
