def should_write_back_preference(
    *,
    key: str,
    observations: list[str],
    explicit: bool,
) -> bool:
    if not observations:
        return False

    if explicit and len(observations) >= 1:
        return True

    return len(set(observations)) == 1 and len(observations) >= 2 and key != ""
