from __future__ import annotations

from typing import Protocol


class MobilityProvider(Protocol):
    def get_route(self, origin: str, destination: str, mobility: str) -> dict[str, object]: ...


class MockMobilityProvider:
    def get_route(self, origin: str, destination: str, mobility: str) -> dict[str, object]:
        return {
            "origin": origin,
            "destination": destination,
            "mobility": mobility,
            "travel_minutes": 35,
            "transfer_count": 1,
        }


class LiveMobilityProvider:
    def get_route(self, origin: str, destination: str, mobility: str) -> dict[str, object]:
        return MockMobilityProvider().get_route(origin, destination, mobility)
