from agents import function_tool

from app.providers.navigation import MockNavigationProvider


@function_tool
def build_navigation_link(destination: str) -> dict[str, str]:
    """根据目的地生成导航链接。通常用于用户确认方案之后。"""
    return MockNavigationProvider().build_link(destination)
