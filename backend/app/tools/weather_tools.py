from agents import function_tool

from app.providers.weather import MockWeatherProvider


@function_tool
def get_weather_forecast(area: str, date: str) -> dict[str, object]:
    """查询某个区域在指定日期的天气摘要。"""
    return MockWeatherProvider().get_forecast(area, date)
