from app.schemas.trip_session import TripSession


def test_trip_session_tracks_missing_slots() -> None:
    session = TripSession(
        id="s1",
        status="clarifying",
        missing_slots=["time_scope", "mobility_options"],
    )

    assert "mobility_options" in session.missing_slots
