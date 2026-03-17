from __future__ import annotations

from app.schemas.candidate_plan import CandidatePlan
from app.services.plan_ranker import rank_candidate_plans


PLAN_LIBRARY = {
    "walking": [
        {
            "id": "walk-1",
            "title": "武康路慢逛 + 街角咖啡",
            "theme": "轻松散步",
            "area_or_route": "徐汇衡复风貌区",
            "stops": ["武康路", "安福路", "街角咖啡馆"],
            "estimated_total_duration": "半天",
            "estimated_budget": "120-180 元",
            "estimated_one_way_travel_time": "20 分钟以内",
            "walking_or_riding_load": "低",
        },
        {
            "id": "walk-2",
            "title": "静安寺周边闲逛 + 甜品补给",
            "theme": "城市闲逛",
            "area_or_route": "静安寺商圈",
            "stops": ["静安公园", "愚园路", "甜品店"],
            "estimated_total_duration": "半天",
            "estimated_budget": "150-220 元",
            "estimated_one_way_travel_time": "25 分钟以内",
            "walking_or_riding_load": "低",
        },
        {
            "id": "walk-3",
            "title": "前滩滨江散步 + 看江景",
            "theme": "滨水放空",
            "area_or_route": "前滩休闲公园",
            "stops": ["滨江步道", "前滩太古里", "江景平台"],
            "estimated_total_duration": "半天",
            "estimated_budget": "80-160 元",
            "estimated_one_way_travel_time": "30 分钟以内",
            "walking_or_riding_load": "中低",
        },
    ],
    "public_transit": [
        {
            "id": "transit-1",
            "title": "西岸看展 + 咖啡休息",
            "theme": "逛展拍照",
            "area_or_route": "西岸滨江",
            "stops": ["西岸美术馆", "滨江步道", "咖啡店"],
            "estimated_total_duration": "半天",
            "estimated_budget": "180-260 元",
            "estimated_one_way_travel_time": "35 分钟",
            "walking_or_riding_load": "中",
        },
        {
            "id": "transit-2",
            "title": "上生新所闲逛 + 吃点好吃的",
            "theme": "城市闲逛",
            "area_or_route": "上生新所",
            "stops": ["园区散步", "小店", "晚餐"],
            "estimated_total_duration": "半天",
            "estimated_budget": "160-240 元",
            "estimated_one_way_travel_time": "30-40 分钟",
            "walking_or_riding_load": "低",
        },
        {
            "id": "transit-3",
            "title": "愚园路到中山公园轻松串逛",
            "theme": "街区散步",
            "area_or_route": "愚园路片区",
            "stops": ["愚园路", "中山公园", "咖啡甜品"],
            "estimated_total_duration": "半天",
            "estimated_budget": "120-200 元",
            "estimated_one_way_travel_time": "25-35 分钟",
            "walking_or_riding_load": "低",
        },
    ],
    "public_transit+shared_bike": [
        {
            "id": "mix-1",
            "title": "徐汇滨江骑一段 + 咖啡放空",
            "theme": "骑行探索",
            "area_or_route": "徐汇滨江",
            "stops": ["龙美术馆外侧", "滨江骑行段", "咖啡店"],
            "estimated_total_duration": "半天",
            "estimated_budget": "100-180 元",
            "estimated_one_way_travel_time": "35-45 分钟",
            "walking_or_riding_load": "中",
        },
        {
            "id": "mix-2",
            "title": "苏州河沿线慢骑 + 逛市集",
            "theme": "城市骑行",
            "area_or_route": "苏州河步道",
            "stops": ["步道段", "桥边拍照点", "小市集"],
            "estimated_total_duration": "半天",
            "estimated_budget": "80-150 元",
            "estimated_one_way_travel_time": "30-40 分钟",
            "walking_or_riding_load": "中",
        },
        {
            "id": "mix-3",
            "title": "前滩骑行 + 商场吃饭",
            "theme": "轻运动",
            "area_or_route": "前滩片区",
            "stops": ["前滩江边", "共享单车段", "商场餐厅"],
            "estimated_total_duration": "半天",
            "estimated_budget": "120-220 元",
            "estimated_one_way_travel_time": "40 分钟左右",
            "walking_or_riding_load": "中",
        },
    ],
    "driving": [
        {
            "id": "drive-1",
            "title": "佘山附近放空 + 吃农家菜",
            "theme": "开车放风",
            "area_or_route": "佘山片区",
            "stops": ["山脚步道", "咖啡店", "农家菜"],
            "estimated_total_duration": "一天",
            "estimated_budget": "220-380 元",
            "estimated_one_way_travel_time": "50-70 分钟",
            "walking_or_riding_load": "低",
        },
        {
            "id": "drive-2",
            "title": "滴水湖周边兜风 + 看湖景",
            "theme": "远一点的放空",
            "area_or_route": "滴水湖",
            "stops": ["湖边", "观景点", "简餐"],
            "estimated_total_duration": "一天",
            "estimated_budget": "200-320 元",
            "estimated_one_way_travel_time": "60-80 分钟",
            "walking_or_riding_load": "低",
        },
        {
            "id": "drive-3",
            "title": "青西郊野公园慢逛 + 晚点回城",
            "theme": "自然系闲逛",
            "area_or_route": "青西郊野公园",
            "stops": ["公园步道", "观景点", "周边餐馆"],
            "estimated_total_duration": "一天",
            "estimated_budget": "180-300 元",
            "estimated_one_way_travel_time": "70 分钟左右",
            "walking_or_riding_load": "中低",
        },
    ],
}


def _intent_fit_bonus(activity_intent: str, template: dict[str, str]) -> float:
    content = " ".join(
        [
            template.get("title", ""),
            template.get("theme", ""),
            template.get("area_or_route", ""),
            " ".join(template.get("stops", [])),
        ]
    )
    keyword_map = {
        "relaxed_walk": ["慢逛", "散步", "闲逛", "放空", "江景", "步道"],
        "exhibition_walk": ["展", "美术馆", "拍照", "内容"],
        "city_stroll": ["咖啡", "甜品", "餐", "小店", "吃"],
        "urban_explore": ["骑", "骑行", "慢骑", "探索", "滨江"],
        "scenic_outing": ["湖", "公园", "郊野", "山", "风景", "景"],
    }
    keywords = keyword_map.get(activity_intent, [])
    hits = sum(1 for keyword in keywords if keyword in content)
    return min(hits * 0.06, 0.18)


def _fit_reason(preferred_mobility: str, activity_intent: str) -> str:
    mobility_reason = {
        "walking": "你这次更适合低负担、近距离、无需折腾换乘的路线。",
        "public_transit": "公共交通更适合城市内轻松串逛，不需要为停车分心。",
        "public_transit+shared_bike": "地铁加共享单车可以把“远一点但不累”这件事平衡得比较好。",
        "driving": "开车更适合把活动范围拉开，去更远一点的区域放风。",
    }.get(preferred_mobility, f"适合以 {preferred_mobility} 的方式完成一次低负担出行。")
    intent_reason = {
        "relaxed_walk": "我会优先把节奏放慢，避开过度折返和太满的行程。",
        "exhibition_walk": "我会优先保留更有内容、值得专门过去一趟的点位。",
        "city_stroll": "我会优先挑“能吃能逛”的组合，避免只有单一停留点。",
        "urban_explore": "我会优先挑带一点探索感、移动效率又还不错的路线。",
        "scenic_outing": "我会优先考虑景观更开阔、能明显换个环境的目的地。",
    }.get(activity_intent, "我会优先保持路线轻松且可直接执行。")
    return f"{mobility_reason}{intent_reason}"


def generate_candidate_plans(
    *,
    preferred_mobility: str,
    activity_intent: str,
    reachable_areas: list[str],
) -> list[CandidatePlan]:
    templates = PLAN_LIBRARY.get(preferred_mobility) or PLAN_LIBRARY["public_transit"]
    fit_reason = _fit_reason(preferred_mobility, activity_intent)

    plans: list[CandidatePlan] = []
    for index, template in enumerate(templates[:3]):
        area = reachable_areas[index] if index < len(reachable_areas) else template["area_or_route"]
        intent_fit_bonus = _intent_fit_bonus(activity_intent, template)
        plans.append(
            CandidatePlan(
                id=template["id"],
                title=template["title"],
                theme=template["theme"],
                fit_reason=fit_reason,
                recommended_mobility=preferred_mobility,
                fallback_mobility="public_transit" if preferred_mobility == "walking" else "taxi",
                area_or_route=area,
                stops=template["stops"],
                estimated_total_duration=template["estimated_total_duration"],
                estimated_budget=template["estimated_budget"],
                estimated_one_way_travel_time=template["estimated_one_way_travel_time"],
                walking_or_riding_load=template["walking_or_riding_load"],
                mobility_score=1.0 - index * 0.08 + intent_fit_bonus,
                weather_score=0.82 - index * 0.04,
                poi_validity_score=0.86 - index * 0.05 + intent_fit_bonus / 2,
            )
        )

    return rank_candidate_plans(plans)
