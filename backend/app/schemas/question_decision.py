from pydantic import BaseModel


class QuestionDecision(BaseModel):
    should_ask: bool
    question_goal: str | None = None
    expected_information_gain: float = 0.0
    blocking_level: str = "none"
    default_if_skipped: str | None = None
