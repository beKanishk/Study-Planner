from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.calcom import CalComTools
from tools.calendar_tools import schedule_session, get_schedule
from config.config import GOOGLE_API_KEY
from config.database import agno_db
from datetime import datetime

calendar_agent = Agent(
    name="CalendarAgent",
    model=Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY),
    tools=[
        CalComTools(user_timezone="Asia/Calcutta"),  # Set your timezone
        schedule_session,
        get_schedule
    ],
    db=agno_db,
    instructions=[
        f"You are a scheduling assistant. Today is {datetime.now()}.",
        "Schedule study sessions and track calendar using Cal.com.",
        "Check available slots before making bookings.",
        "Always confirm important details before making bookings or changes."
    ],
    enable_user_memories=True,
)