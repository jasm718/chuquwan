from __future__ import annotations

from typing import Protocol


class NavigationProvider(Protocol):
    def build_link(self, destination: str) -> dict[str, str]: ...


class MockNavigationProvider:
    def build_link(self, destination: str) -> dict[str, str]:
        return {
            "destination": destination,
            "url": f"https://maps.example.com/?destination={destination}",
        }


class LiveNavigationProvider:
    def build_link(self, destination: str) -> dict[str, str]:
        return MockNavigationProvider().build_link(destination)
