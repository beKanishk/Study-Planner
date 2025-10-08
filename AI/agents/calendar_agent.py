from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.googlecalendar import GoogleCalendarTools
from tools.calendar_tools import schedule_session, get_schedule
from config.config import GOOGLE_API_KEY
from config.database import agno_db
import datetime
from tzlocal import get_localzone_name

calendar_agent = Agent(
    name="CalendarAgent",
    model=Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY),
    tools=[
        GoogleCalendarTools(
            credentials_path="utils\client_secret_307668513906-493p358gv8q1d6v0isv0g2go0v5fnmuj.apps.googleusercontent.com.json",  # OAuth credentials
            allow_update=True  # Enable create/update operations
        ),
        schedule_session,
        get_schedule
    ],
    db=agno_db,
    instructions=[
        f"You are a scheduling assistant. Today is {datetime.datetime.now()} and timezone is {get_localzone_name()}.",
        "Schedule study sessions and track calendar using Google Calendar.",
        "Create events based on provided details."
    ],
    enable_user_memories=True,
)