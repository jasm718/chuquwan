from __future__ import annotations

from app.schemas.question_decision import QuestionDecision


PRIORITY = [
    "time_scope",
    "mobility_options",
    "activity_intent",
    "distance_tolerance",
    "party",
    "budget",
]

MINIMUM_INFORMATION_SLOTS = {
    "time_scope",
    "mobility_options",
    "activity_intent",
    "distance_tolerance",
}


def choose_next_question(
    *,
    missing_slots: list[str],
    question_history: list[str],
) -> QuestionDecision:
    remaining_slots = [slot for slot in PRIORITY if slot in missing_slots and slot not in question_history]

    has_minimum_information = not any(slot in missing_slots for slot in MINIMUM_INFORMATION_SLOTS)
    reached_question_limit = len(question_history) >= 3

    if has_minimum_information or reached_question_limit or not remaining_slots:
        return QuestionDecision(
            should_ask=False,
            blocking_level="none",
        )

    next_slot = remaining_slots[0]

    return QuestionDecision(
        should_ask=True,
        question_goal=next_slot,
        expected_information_gain=1.0,
        blocking_level="high" if next_slot in MINIMUM_INFORMATION_SLOTS else "medium",
    )
