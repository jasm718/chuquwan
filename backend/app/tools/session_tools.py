from agents import RunContextWrapper, function_tool

from app.agent.context import TravelAgentContext
from app.db.session import SessionLocal
from app.repositories.trip_session_repo import TripSessionRepository
from app.schemas.trip_session import TripSession


@function_tool
def get_trip_session(
    ctx: RunContextWrapper[TravelAgentContext],
    session_id: str | None = None,
) -> dict[str, object]:
    """读取当前出行会话状态，供 agent 判断是继续追问还是生成方案。"""
    target_session_id = session_id or ctx.context.session_id

    with SessionLocal() as db:
        session = TripSessionRepository(db).get(target_session_id)

    if session is None:
        session = TripSession(
            id=target_session_id,
            status="clarifying",
        )

    return session.model_dump(exclude_none=True)
