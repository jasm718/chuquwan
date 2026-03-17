from __future__ import annotations

from sqlalchemy.orm import Session

from app.db.models import TripSessionModel
from app.schemas.trip_session import TripSession


class TripSessionRepository:
    def __init__(self, session: Session):
        self.session = session

    def get(self, session_id: str) -> TripSession | None:
        model = self.session.get(TripSessionModel, session_id)
        if model is None:
            return None
        return TripSession.model_validate(model, from_attributes=True)

    def create(self, trip_session: TripSession) -> TripSession:
        payload = trip_session.model_dump(exclude_none=True)
        payload["candidate_plans"] = [plan.model_dump() for plan in trip_session.candidate_plans]
        model = TripSessionModel(**payload)
        self.session.add(model)
        self.session.commit()
        self.session.refresh(model)
        return TripSession.model_validate(model, from_attributes=True)
