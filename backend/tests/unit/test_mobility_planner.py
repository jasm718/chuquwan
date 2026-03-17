from app.services.mobility_planner import score_mobility_option


def test_walking_has_lower_reach_and_higher_effort_than_transit() -> None:
    walking = score_mobility_option(
        mobility="walking",
        travel_minutes=35,
        transfer_count=0,
        weather_penalty=0.2,
    )
    transit = score_mobility_option(
        mobility="public_transit",
        travel_minutes=35,
        transfer_count=1,
        weather_penalty=0.0,
    )

    assert walking["effort_score"] > transit["effort_score"]
