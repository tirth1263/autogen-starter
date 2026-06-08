from main import DEFAULT_BASE_URL, DEFAULT_MODEL, get_current_time


def test_get_current_time_returns_utc_time() -> None:
    result = get_current_time("UTC")

    assert "The current time in UTC is" in result
    assert "UTC" in result


def test_get_current_time_handles_unknown_timezone() -> None:
    result = get_current_time("Mars/Olympus_Mons")

    assert "Unknown timezone" in result
    assert "Mars/Olympus_Mons" in result


def test_nebius_defaults_are_configured() -> None:
    assert DEFAULT_BASE_URL == "https://api.tokenfactory.nebius.com/v1/"
    assert DEFAULT_MODEL == "Qwen/Qwen3-30B-A3B"
