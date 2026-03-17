from urllib.parse import quote

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.db.session import SessionLocal
from app.providers.navigation import MockNavigationProvider
from app.repositories.trip_session_repo import TripSessionRepository


router = APIRouter(prefix="/api/actions", tags=["actions"])


class NavigationRequest(BaseModel):
    session_id: str
    plan_id: str | None = None
    destination: str
    confirmed: bool = False


@router.post("/navigation")
async def build_navigation(request: NavigationRequest) -> dict[str, str | None]:
    if not request.confirmed:
        raise HTTPException(status_code=400, detail="需要用户确认后才能执行导航动作")

    navigation_provider = MockNavigationProvider()

    with SessionLocal() as db:
        session_repo = TripSessionRepository(db)
        session = session_repo.get(request.session_id)
        if session is None:
            raise HTTPException(status_code=404, detail="未找到对应的出行会话")

        selected_plan = None
        if request.plan_id is not None:
            selected_plan = next((plan for plan in session.candidate_plans if plan.id == request.plan_id), None)
            if selected_plan is None:
                raise HTTPException(status_code=404, detail="未找到对应的候选方案")

        destination = request.destination
        if selected_plan is not None:
            destination = selected_plan.area_or_route or selected_plan.title
            session.selected_plan_id = selected_plan.id
            session.status = "confirmed"
        else:
            session.status = "confirmed"

        session.tool_call_history.append({"tool": "navigation", "target": destination})
        session_repo.save(session)

    payload = navigation_provider.build_link(quote(destination))

    return {
        "session_id": request.session_id,
        "plan_id": request.plan_id,
        "destination": destination,
        "selected_plan_title": selected_plan.title if selected_plan is not None else None,
        "url": payload["url"],
    }
