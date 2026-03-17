from app.providers.weather import MockWeatherProvider


def test_mock_weather_provider_returns_normalized_shape() -> None:
    provider = MockWeatherProvider()
    result = provider.get_forecast("shanghai", "2026-03-21")

    assert "summary" in result
