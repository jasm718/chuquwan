from __future__ import annotations

from app.schemas.candidate_plan import CandidatePlan


def rank_candidate_plans(plans: list[CandidatePlan]) -> list[CandidatePlan]:
    return sorted(
        plans,
        key=lambda plan: (
            -(plan.mobility_score or 0),
            -(plan.weather_score or 0),
            -(plan.poi_validity_score or 0),
        ),
    )
