from app.schemas.user_profile import UserProfile


def test_user_profile_supports_mobility_preferences() -> None:
    profile = UserProfile(
        id="u1",
        home_city="上海",
        mobility_preferences=["public_transit", "shared_bike"],
    )

    assert "public_transit" in profile.mobility_preferences
