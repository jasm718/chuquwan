from agents import function_tool

from app.providers.mobility import MockMobilityProvider


@function_tool
def get_mobility_estimate(origin: str, destination: str, mobility: str) -> dict[str, object]:
    """估算某种出行方式下从起点到终点的通勤时间。"""
    return MockMobilityProvider().get_route(origin, destination, mobility)
