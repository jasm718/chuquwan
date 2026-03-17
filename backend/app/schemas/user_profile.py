from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field


class UserProfile(BaseModel):
    id: str
    home_city: str | None = None
    frequent_areas: list[str] = Field(default_factory=list)
    mobility_preferences: list[str] = Field(default_factory=list)
    activity_preferences: list[str] = Field(default_factory=list)
    budget_preference: str | None = None
    time_preference: str | None = None
    pace_preference: str | None = None
    hard_constraints: list[str] = Field(default_factory=list)
    memory_confidence: dict[str, float] = Field(default_factory=dict)
    created_at: datetime | None = None
    updated_at: datetime | None = None
