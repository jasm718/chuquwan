from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field

from app.schemas.candidate_plan import CandidatePlan


class TripSession(BaseModel):
    id: str
    status: str
    session_goal: str | None = None
    time_scope: str | None = None
    party: str | None = None
    mobility_options: list[str] = Field(default_factory=list)
    preferred_mobility: str | None = None
    distance_tolerance: str | None = None
    activity_intent: str | None = None
    weather_sensitivity: str | None = None
    missing_slots: list[str] = Field(default_factory=list)
    question_history: list[str] = Field(default_factory=list)
    tool_call_history: list[dict[str, str]] = Field(default_factory=list)
    candidate_plans: list[CandidatePlan] = Field(default_factory=list)
    selected_plan_id: str | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None
