from agents import function_tool


@function_tool
def get_user_profile(user_id: str) -> dict[str, object]:
    return {
        "user_id": user_id,
        "home_city": "上海",
        "mobility_preferences": [],
        "activity_preferences": [],
    }
