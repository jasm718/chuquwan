from agents import Agent

from app.agent.context import TravelAgentContext
from app.agent.instructions import get_travel_agent_instructions
from app.schemas.agent_payload import TravelAgentReply
from app.tools.mobility_tools import get_mobility_estimate
from app.tools.navigation_tools import build_navigation_link
from app.tools.poi_tools import validate_poi
from app.tools.profile_tools import get_user_profile
from app.tools.session_tools import get_trip_session
from app.tools.weather_tools import get_weather_forecast


def build_travel_agent() -> Agent[TravelAgentContext]:
    return Agent[TravelAgentContext](
        name="travel-agent",
        instructions=get_travel_agent_instructions(),
        output_type=TravelAgentReply,
        tools=[
            get_user_profile,
            get_trip_session,
            get_weather_forecast,
            get_mobility_estimate,
            validate_poi,
            build_navigation_link,
        ],
    )
