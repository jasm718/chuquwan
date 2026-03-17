from agents import RunContextWrapper, function_tool

from app.agent.context import TravelAgentContext
from app.db.session import SessionLocal
from app.repositories.user_profile_repo import UserProfileRepository
from app.schemas.user_profile import UserProfile


@function_tool
def get_user_profile(
    ctx: RunContextWrapper[TravelAgentContext],
    user_id: str | None = None,
) -> dict[str, object]:
    """读取用户画像，如果数据库中不存在则返回一个默认画像摘要。"""
    profile_id = user_id or ctx.context.user_id

    with SessionLocal() as db:
        profile = UserProfileRepository(db).get(profile_id)

    if profile is None:
        profile = UserProfile(
            id=profile_id,
            home_city=ctx.context.home_city,
        )

    return profile.model_dump(exclude_none=True)
