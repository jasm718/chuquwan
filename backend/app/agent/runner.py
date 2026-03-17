from __future__ import annotations

import json
from dataclasses import asdict

from agents import Runner

from app.agent.context import TravelAgentContext
from app.agent.travel_agent import build_travel_agent
from app.core.config import build_agent_run_config, get_openai_api_key
from app.db.session import SessionLocal
from app.providers.mobility import MockMobilityProvider
from app.providers.poi import MockPOIProvider
from app.providers.weather import MockWeatherProvider
from app.repositories.trip_session_repo import TripSessionRepository
from app.repositories.user_profile_repo import UserProfileRepository
from app.schemas.agent_payload import SessionPatch, TravelAgentReply
from app.schemas.candidate_plan import CandidatePlan
from app.schemas.trip_session import TripSession
from app.schemas.user_profile import UserProfile
from app.services.plan_generator import generate_candidate_plans


QUESTION_OPTION_FALLBACKS = {
    "time_scope": [
        {"label": "半天就好", "value": "这次半天就好"},
        {"label": "一天都可以", "value": "这次安排一天"},
        {"label": "晚上出门", "value": "今晚想出去走走"},
    ],
    "mobility_options": [
        {"label": "步行附近逛逛", "value": "想步行附近逛逛"},
        {"label": "公共交通 + 共享单车", "value": "想用公共交通加共享单车"},
        {"label": "开车去远一点", "value": "想开车去远一点"},
    ],
    "activity_intent": [
        {"label": "轻松散步放空", "value": "想轻松一点，不想太累"},
        {"label": "逛展或有内容", "value": "想找点有内容可逛的地方"},
        {"label": "吃点东西顺便逛", "value": "想吃点东西顺便逛逛"},
    ],
    "distance_tolerance": [
        {"label": "离我近一点", "value": "别太远，近一点就好"},
        {"label": "40 分钟内都行", "value": "40分钟内都可以"},
        {"label": "远一点也行", "value": "愿意去远一点"},
    ],
}
def _default_profile(user_id: str, home_city: str) -> UserProfile:
    return UserProfile(
        id=user_id,
        home_city=home_city,
    )


def _session_snapshot(session: TripSession) -> dict[str, object]:
    return {
        "id": session.id,
        "status": session.status,
        "session_goal": session.session_goal,
        "time_scope": session.time_scope,
        "preferred_mobility": session.preferred_mobility,
        "mobility_options": session.mobility_options,
        "distance_tolerance": session.distance_tolerance,
        "activity_intent": session.activity_intent,
        "weather_sensitivity": session.weather_sensitivity,
        "missing_slots": session.missing_slots,
        "question_history": session.question_history,
        "candidate_plan_titles": [plan.title for plan in session.candidate_plans],
        "selected_plan_id": session.selected_plan_id,
    }


def _prompt_for_agent(*, message: str, profile: UserProfile, session: TripSession) -> str:
    prompt_payload = {
        "用户画像": profile.model_dump(exclude_none=True),
        "当前会话": _session_snapshot(session),
        "用户最新消息": message,
        "你的任务": [
            "先用工具核对当前 session 和 profile。",
            "如果信息不足，只问一个问题，并给 2-3 个选项。",
            "如果信息足够，直接输出 2-3 个可执行方案。",
            "输出方案前，尽量用天气、路线、POI 工具做基础校验。",
        ],
    }
    return json.dumps(prompt_payload, ensure_ascii=False, indent=2)


def _infer_missing_slots(session: TripSession) -> list[str]:
    missing_slots: list[str] = []

    if not session.time_scope:
        missing_slots.append("time_scope")
    if not session.preferred_mobility:
        missing_slots.append("mobility_options")
    if not session.activity_intent:
        missing_slots.append("activity_intent")
    if not session.distance_tolerance:
        missing_slots.append("distance_tolerance")

    return list(dict.fromkeys(missing_slots))


def _apply_session_patch(session: TripSession, patch: SessionPatch) -> TripSession:
    if patch.session_goal is not None:
        session.session_goal = patch.session_goal
    if patch.time_scope is not None:
        session.time_scope = patch.time_scope
    if patch.preferred_mobility is not None:
        session.preferred_mobility = patch.preferred_mobility
    if patch.mobility_options:
        session.mobility_options = patch.mobility_options
    elif patch.preferred_mobility and patch.preferred_mobility not in session.mobility_options:
        session.mobility_options = [*session.mobility_options, patch.preferred_mobility]
    if patch.distance_tolerance is not None:
        session.distance_tolerance = patch.distance_tolerance
    if patch.activity_intent is not None:
        session.activity_intent = patch.activity_intent
    if patch.weather_sensitivity is not None:
        session.weather_sensitivity = patch.weather_sensitivity
    if session.session_goal is None:
        session.session_goal = "nearby_outing"
    return session


def _fallback_reachable_areas(session: TripSession) -> list[str]:
    mapping = {
        "walking": ["徐汇衡复风貌区", "静安寺商圈", "武康路片区"],
        "public_transit": ["西岸滨江", "上生新所", "愚园路片区"],
        "public_transit+shared_bike": ["徐汇滨江", "苏州河步道", "前滩片区"],
        "driving": ["佘山片区", "滴水湖", "青西郊野公园"],
        "bicycle": ["徐汇滨江", "苏州河步道", "前滩片区"],
        "taxi": ["西岸滨江", "上生新所", "前滩片区"],
    }
    return mapping.get(session.preferred_mobility or "public_transit", mapping["public_transit"])


def _fallback_plans(session: TripSession) -> list[CandidatePlan]:
    return generate_candidate_plans(
        preferred_mobility=session.preferred_mobility or "public_transit",
        activity_intent=session.activity_intent or "city_stroll",
        reachable_areas=_fallback_reachable_areas(session),
    )


def _enrich_plans(session: TripSession, plans: list[CandidatePlan]) -> list[CandidatePlan]:
    weather_provider = MockWeatherProvider()
    mobility_provider = MockMobilityProvider()
    poi_provider = MockPOIProvider()

    enriched: list[CandidatePlan] = []
    for plan in plans:
        area = plan.area_or_route or plan.title
        mobility = plan.recommended_mobility or session.preferred_mobility or "public_transit"
        weather = weather_provider.get_forecast(area, session.time_scope or "this_weekend")
        route = mobility_provider.get_route(session.home_city if hasattr(session, "home_city") else "上海", area, mobility)
        poi = poi_provider.validate(area)

        verified_facts = list(plan.verified_facts)
        if not verified_facts:
            verified_facts = [
                f"天气：{weather['summary']}",
                f"单程约 {route['travel_minutes']} 分钟",
                "地点状态：开放" if poi["is_open"] else "地点状态：待确认",
            ]

        pending_confirmations = list(plan.pending_confirmations)
        if not pending_confirmations:
            pending_confirmations = ["确认后生成导航"]

        risk_flags = list(plan.risk_flags)
        if plan.walking_or_riding_load in {"中", "中高"} and "步行 / 骑行负担略高" not in risk_flags:
            risk_flags.append("步行 / 骑行负担略高")
        if not poi["is_open"] and "营业状态待二次确认" not in risk_flags:
            risk_flags.append("营业状态待二次确认")

        enriched.append(
            plan.model_copy(
                update={
                    "recommended_mobility": mobility,
                    "estimated_one_way_travel_time": plan.estimated_one_way_travel_time or f"{route['travel_minutes']} 分钟",
                    "verified_facts": verified_facts,
                    "pending_confirmations": pending_confirmations,
                    "risk_flags": risk_flags,
                }
            )
        )
    return enriched


def _normalize_reply(reply: TravelAgentReply, session: TripSession) -> TravelAgentReply:
    if reply.kind == "question" and not reply.options:
        question_goal = reply.question_goal or "mobility_options"
        return reply.model_copy(update={"options": QUESTION_OPTION_FALLBACKS.get(question_goal, [])})

    if reply.kind == "plans" and not reply.plans:
        fallback_plans = _enrich_plans(session, _fallback_plans(session))
        return reply.model_copy(update={"plans": fallback_plans})

    if reply.kind == "plans":
        return reply.model_copy(update={"plans": _enrich_plans(session, reply.plans)})

    return reply


async def run_travel_agent(*, message: str, user_id: str, session_id: str) -> dict[str, object]:
    _ = get_openai_api_key()

    with SessionLocal() as db:
        session_repo = TripSessionRepository(db)
        user_profile_repo = UserProfileRepository(db)

        session = session_repo.get_or_create(session_id)
        profile = user_profile_repo.get(user_id) or _default_profile(user_id, "上海")

    context = TravelAgentContext(
        user_id=user_id,
        session_id=session_id,
        home_city=profile.home_city or "上海",
        message_history=[message],
    )
    session.missing_slots = _infer_missing_slots(session)

    agent = build_travel_agent()
    try:
        result = await Runner.run(
            agent,
            input=_prompt_for_agent(message=message, profile=profile, session=session),
            context=context,
            max_turns=8,
            run_config=build_agent_run_config(),
        )
        reply = result.final_output_as(TravelAgentReply, raise_if_incorrect_type=True)
    except Exception as exc:  # pragma: no cover - 当前阶段先做功能闭环，异常通过运行时暴露
        raise RuntimeError(f"Agents SDK 运行失败：{exc}") from exc

    session = _apply_session_patch(session, reply.session_patch)
    session.missing_slots = _infer_missing_slots(session)
    session.tool_call_history.extend({"tool": summary, "target": "agent"} for summary in reply.tool_call_summary)
    normalized_reply = _normalize_reply(reply, session)

    with SessionLocal() as db:
        session_repo = TripSessionRepository(db)
        if normalized_reply.kind == "question":
            if normalized_reply.question_goal and normalized_reply.question_goal not in session.question_history:
                session.question_history.append(normalized_reply.question_goal)
            session.status = "clarifying"
            session.candidate_plans = []
            session_repo.save(session)
            return {
                "kind": "question",
                "question_goal": normalized_reply.question_goal,
                "message": normalized_reply.message,
                "options": [option.model_dump() for option in normalized_reply.options],
                "user_id": context.user_id,
                "session_id": context.session_id,
            }

        session.status = "awaiting_confirmation"
        session.candidate_plans = normalized_reply.plans
        session_repo.save(session)
        return {
            "kind": "plans",
            "question_goal": None,
            "message": normalized_reply.message,
            "plans": [plan.model_dump() for plan in normalized_reply.plans],
            "user_id": context.user_id,
            "session_id": context.session_id,
            "session": asdict(context),
        }
