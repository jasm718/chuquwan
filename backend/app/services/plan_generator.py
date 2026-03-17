from __future__ import annotations

from app.schemas.candidate_plan import CandidatePlan
from app.services.plan_ranker import rank_candidate_plans


def generate_candidate_plans(
    *,
    preferred_mobility: str,
    activity_intent: str,
    reachable_areas: list[str],
) -> list[CandidatePlan]:
    theme = "轻松散步" if activity_intent == "relaxed_walk" else "城市闲逛"

    plans = [
        CandidatePlan(
            id=f"{preferred_mobility}-{index}",
            title=f"{area} · {theme}",
            theme=theme,
            fit_reason=f"适合以 {preferred_mobility} 的方式完成一次低负担出行。",
            recommended_mobility=preferred_mobility,
            area_or_route=area,
            mobility_score=1.0 - index * 0.1,
            weather_score=0.8,
            poi_validity_score=0.7,
        )
        for index, area in enumerate(reachable_areas[:3])
    ]

    return rank_candidate_plans(plans)
