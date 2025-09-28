from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.calcom import CalComTools
from agno.tools.googlecalendar import GoogleCalendarTools
from agno.tools.todoist import TodoistTools
from agno.tools.email import EmailTools
from agno.models.google import Gemini
from agno.agent import Agent

from config import GOOGLE_API_KEY

calendar_agent = Agent(
    name="Calendar & Scheduling Agent",
    model=Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY),
    tools=[
        CalComTools(user_timezone="America/New_York"),
        GoogleCalendarTools(),
        TodoistTools(),  # Task management with deadlines
        EmailTools()     # Study reminders and notifications
    ],
    instructions=[
        "You are a comprehensive scheduling specialist for study planning.",
        "Manage study sessions, deadlines, task assignments, and send reminders.",
        "Create, reschedule, and track all study-related calendar events and tasks.",
        "Send email notifications for important deadlines and study milestones."
    ]
)