from pydantic import BaseModel
from fastapi import APIRouter

from app.agent.runner import run_travel_agent


router = APIRouter(prefix="/api/chat", tags=["chat"])


class ChatRequest(BaseModel):
    user_id: str
    session_id: str
    message: str


@router.post("")
async def chat(request: ChatRequest) -> dict[str, object]:
    return await run_travel_agent(
        message=request.message,
        user_id=request.user_id,
        session_id=request.session_id,
    )
