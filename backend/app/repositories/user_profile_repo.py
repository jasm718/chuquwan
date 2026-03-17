from __future__ import annotations

from sqlalchemy.orm import Session

from app.db.models import UserProfileModel
from app.schemas.user_profile import UserProfile


class UserProfileRepository:
    def __init__(self, session: Session):
        self.session = session

    def get(self, profile_id: str) -> UserProfile | None:
        model = self.session.get(UserProfileModel, profile_id)
        if model is None:
            return None
        return UserProfile.model_validate(model, from_attributes=True)

    def create(self, profile: UserProfile) -> UserProfile:
        model = UserProfileModel(**profile.model_dump(exclude_none=True))
        self.session.add(model)
        self.session.commit()
        self.session.refresh(model)
        return UserProfile.model_validate(model, from_attributes=True)
