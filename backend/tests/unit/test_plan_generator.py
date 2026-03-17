from app.services.plan_generator import generate_candidate_plans


def test_walking_only_user_gets_nearby_plan() -> None:
    plans = generate_candidate_plans(
        preferred_mobility="walking",
        activity_intent="relaxed_walk",
        reachable_areas=["xuhui_local"],
    )

    assert plans[0].recommended_mobility == "walking"
