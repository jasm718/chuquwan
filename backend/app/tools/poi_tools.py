from agents import function_tool

from app.providers.poi import MockPOIProvider


@function_tool
def validate_poi(area: str) -> dict[str, object]:
    """校验一个片区或地点当前是否适合作为候选方案。"""
    return MockPOIProvider().validate(area)
