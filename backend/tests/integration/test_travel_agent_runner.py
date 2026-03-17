import pytest

from app.agent.runner import run_travel_agent


@pytest.mark.asyncio
async def test_agent_asks_mobility_for_vague_request() -> None:
    result = await run_travel_agent(
        message="周末想出去逛逛",
        user_id="u1",
        session_id="s1",
    )

    assert result["kind"] == "question"
    assert result["question_goal"] == "mobility_options"
