from fastapi import FastAPI

from app.api.actions import router as actions_router
from app.api.chat import router as chat_router


app = FastAPI(title="Travel Agent API")
app.include_router(chat_router)
app.include_router(actions_router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
