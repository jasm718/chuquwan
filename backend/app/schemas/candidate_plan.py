from __future__ import annotations

from pydantic import BaseModel, Field


class CandidatePlan(BaseModel):
    id: str
    title: str
    theme: str | None = None
    fit_reason: str | None = None
    recommended_mobility: str | None = None
    fallback_mobility: str | None = None
    area_or_route: str | None = None
    stops: list[str] = Field(default_factory=list)
    estimated_total_duration: str | None = None
    estimated_budget: str | None = None
    estimated_one_way_travel_time: str | None = None
    walking_or_riding_load: str | None = None
    weather_score: float | None = None
    mobility_score: float | None = None
    poi_validity_score: float | None = None
    risk_flags: list[str] = Field(default_factory=list)
    verified_facts: list[str] = Field(default_factory=list)
    pending_confirmations: list[str] = Field(default_factory=list)
