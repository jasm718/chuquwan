from pydantic import BaseModel
from fastapi import APIRouter, HTTPException


router = APIRouter(prefix="/api/actions", tags=["actions"])


class NavigationRequest(BaseModel):
    destination: str
    confirmed: bool = False


@router.post("/navigation")
async def build_navigation(request: NavigationRequest) -> dict[str, str]:
    if not request.confirmed:
        raise HTTPException(status_code=400, detail="需要用户确认后才能执行导航动作")

    return {
        "destination": request.destination,
        "url": f"https://maps.example.com/?destination={request.destination}",
    }
