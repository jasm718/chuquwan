from agents import function_tool


@function_tool
def get_weather_forecast(area: str, date: str) -> dict[str, object]:
    return {
        "area": area,
        "date": date,
        "summary": "晴",
        "weather_penalty": 0.0,
    }
