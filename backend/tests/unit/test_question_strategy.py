from app.services.question_strategy import choose_next_question


def test_mobility_priority_is_higher_than_budget() -> None:
    decision = choose_next_question(
        missing_slots=["budget", "mobility_options", "activity_intent"],
        question_history=[],
    )

    assert decision.question_goal == "mobility_options"


def test_no_question_when_minimum_info_ready() -> None:
    decision = choose_next_question(
        missing_slots=[],
        question_history=["time_scope", "mobility_options"],
    )

    assert decision.should_ask is False
