from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, String, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class UserProfileModel(Base):
    __tablename__ = "user_profiles"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    home_city: Mapped[str | None] = mapped_column(String(128), nullable=True)
    frequent_areas: Mapped[list[str]] = mapped_column(JSONB, default=list)
    mobility_preferences: Mapped[list[str]] = mapped_column(JSONB, default=list)
    activity_preferences: Mapped[list[str]] = mapped_column(JSONB, default=list)
    hard_constraints: Mapped[list[str]] = mapped_column(JSONB, default=list)
    memory_confidence: Mapped[dict[str, float]] = mapped_column(JSONB, default=dict)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )


class TripSessionModel(Base):
    __tablename__ = "trip_sessions"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    status: Mapped[str] = mapped_column(String(32), default="clarifying")
    session_goal: Mapped[str | None] = mapped_column(String(64), nullable=True)
    time_scope: Mapped[str | None] = mapped_column(String(64), nullable=True)
    party: Mapped[str | None] = mapped_column(String(64), nullable=True)
    mobility_options: Mapped[list[str]] = mapped_column(JSONB, default=list)
    preferred_mobility: Mapped[str | None] = mapped_column(String(64), nullable=True)
    distance_tolerance: Mapped[str | None] = mapped_column(String(64), nullable=True)
    activity_intent: Mapped[str | None] = mapped_column(String(64), nullable=True)
    weather_sensitivity: Mapped[str | None] = mapped_column(String(64), nullable=True)
    missing_slots: Mapped[list[str]] = mapped_column(JSONB, default=list)
    question_history: Mapped[list[str]] = mapped_column(JSONB, default=list)
    tool_call_history: Mapped[list[dict[str, str]]] = mapped_column(JSONB, default=list)
    candidate_plans: Mapped[list[dict[str, object]]] = mapped_column(JSONB, default=list)
    selected_plan_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )


class ChatMessageModel(Base):
    __tablename__ = "chat_messages"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    session_id: Mapped[str] = mapped_column(String(64), index=True)
    role: Mapped[str] = mapped_column(String(32))
    content: Mapped[str] = mapped_column(String)
    structured_payload: Mapped[dict[str, object] | None] = mapped_column(JSONB, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
    )
