from __future__ import annotations

from typing import Protocol


class WeatherProvider(Protocol):
    def get_forecast(self, area: str, date: str) -> dict[str, object]: ...


class MockWeatherProvider:
    def get_forecast(self, area: str, date: str) -> dict[str, object]:
        return {
            "area": area,
            "date": date,
            "summary": "晴",
            "weather_penalty": 0.0,
        }


class LiveWeatherProvider:
    def get_forecast(self, area: str, date: str) -> dict[str, object]:
        return MockWeatherProvider().get_forecast(area, date)
