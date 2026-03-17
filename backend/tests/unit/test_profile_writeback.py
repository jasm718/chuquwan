from app.services.profile_writeback import should_write_back_preference


def test_one_off_choice_should_not_write_back() -> None:
    result = should_write_back_preference(
        key="preferred_mobility",
        observations=["driving"],
        explicit=False,
    )

    assert result is False
