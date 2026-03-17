from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class TravelAgentContext:
    user_id: str
    session_id: str
    home_city: str = "上海"
    message_history: list[str] = field(default_factory=list)
