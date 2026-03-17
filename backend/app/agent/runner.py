from __future__ import annotations

from app.agent.context import TravelAgentContext
from app.agent.travel_agent import build_travel_agent
from app.services.question_strategy import choose_next_question


def _infer_missing_slots(message: str) -> list[str]:
    missing_slots: list[str] = []

    if "周末" not in message and "半天" not in message and "一天" not in message:
        missing_slots.append("time_scope")
    if "步行" not in message and "骑" not in message and "开车" not in message and "地铁" not in message:
        missing_slots.append("mobility_options")
    if "散步" not in message and "咖啡" not in message and "逛展" not in message:
        missing_slots.append("activity_intent")
    missing_slots.append("distance_tolerance")

    return list(dict.fromkeys(missing_slots))


async def run_travel_agent(*, message: str, user_id: str, session_id: str) -> dict[str, object]:
    _ = build_travel_agent()
    context = TravelAgentContext(
        user_id=user_id,
        session_id=session_id,
        message_history=[message],
    )

    decision = choose_next_question(
        missing_slots=_infer_missing_slots(message),
        question_history=[],
    )

    if decision.should_ask:
        return {
            "kind": "question",
            "question_goal": decision.question_goal,
            "message": "这次更希望怎么出行？",
            "user_id": context.user_id,
            "session_id": context.session_id,
        }

    return {
        "kind": "plans",
        "question_goal": None,
        "message": "我已经有足够信息，接下来会给你候选方案。",
        "user_id": context.user_id,
        "session_id": context.session_id,
    }
