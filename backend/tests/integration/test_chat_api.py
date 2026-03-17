import pytest
from httpx import ASGITransport, AsyncClient

from app.main import app


@pytest.mark.asyncio
async def test_chat_api_returns_question_payload() -> None:
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.post(
            "/api/chat",
            json={"user_id": "u1", "session_id": "s1", "message": "周末想出去逛逛"},
        )

    assert response.status_code == 200
    assert response.json()["kind"] in {"question", "plans"}
