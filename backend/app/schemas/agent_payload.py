from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

from app.schemas.candidate_plan import CandidatePlan


class AgentQuestionOption(BaseModel):
    label: str
    value: str


class SessionPatch(BaseModel):
    session_goal: str | None = None
    time_scope: str | None = None
    mobility_options: list[str] = Field(default_factory=list)
    preferred_mobility: str | None = None
    distance_tolerance: str | None = None
    activity_intent: str | None = None
    weather_sensitivity: str | None = None


class TravelAgentReply(BaseModel):
    kind: Literal["question", "plans"]
    message: str
    question_goal: str | None = None
    options: list[AgentQuestionOption] = Field(default_factory=list)
    plans: list[CandidatePlan] = Field(default_factory=list)
    session_patch: SessionPatch = Field(default_factory=SessionPatch)
    tool_call_summary: list[str] = Field(default_factory=list)
