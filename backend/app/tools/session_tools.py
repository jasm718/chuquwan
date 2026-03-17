from agents import function_tool


@function_tool
def get_trip_session(session_id: str) -> dict[str, object]:
    return {
        "session_id": session_id,
        "status": "clarifying",
        "missing_slots": [],
    }
