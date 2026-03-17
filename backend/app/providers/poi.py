from __future__ import annotations

from typing import Protocol


class POIProvider(Protocol):
    def validate(self, area: str) -> dict[str, object]: ...


class MockPOIProvider:
    def validate(self, area: str) -> dict[str, object]:
        return {
            "area": area,
            "is_open": True,
            "needs_reservation": False,
        }


class LivePOIProvider:
    def validate(self, area: str) -> dict[str, object]:
        return MockPOIProvider().validate(area)
