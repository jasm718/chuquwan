from __future__ import annotations

from typing import TypedDict


class MobilityScore(TypedDict):
    travel_minutes: int
    transfer_count: int
    effort_score: float
    weather_penalty: float


BASE_EFFORT = {
    "walking": 0.8,
    "bicycle": 0.6,
    "public_transit": 0.3,
    "public_transit+shared_bike": 0.45,
    "driving": 0.2,
    "taxi": 0.15,
}


def score_mobility_option(
    *,
    mobility: str,
    travel_minutes: int,
    transfer_count: int,
    weather_penalty: float,
) -> MobilityScore:
    base_effort = BASE_EFFORT.get(mobility, 0.5)
    effort_score = base_effort + (travel_minutes / 60) * 0.2 + transfer_count * 0.1 + weather_penalty

    return {
        "travel_minutes": travel_minutes,
        "transfer_count": transfer_count,
        "effort_score": round(effort_score, 2),
        "weather_penalty": weather_penalty,
    }
