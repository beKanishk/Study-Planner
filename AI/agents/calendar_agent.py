# # from agno.agent import Agent
# # from agno.models.openai import OpenAIChat
# # from agno.tools.calcom import CalComTools
# # from agno.tools.googlecalendar import GoogleCalendarTools
# # from agno.tools.todoist import TodoistTools
# # from agno.tools.email import EmailTools
# # from agno.models.google import Gemini
# # from agno.agent import Agent

# # from config import GOOGLE_API_KEY

# # calendar_agent = Agent(
# #     name="Calendar & Scheduling Agent",
# #     model=Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY),
# #     tools=[
# #         CalComTools(user_timezone="America/New_York"),
# #         GoogleCalendarTools(),
# #         TodoistTools(),  # Task management with deadlines
# #         EmailTools()     # Study reminders and notifications
# #     ],
# #     instructions=[
# #         "You are a comprehensive scheduling specialist for study planning.",
# #         "Manage study sessions, deadlines, task assignments, and send reminders.",
# #         "Create, reschedule, and track all study-related calendar events and tasks.",
# #         "Send email notifications for important deadlines and study milestones."
# #     ]
# # )


# # from datetime import datetime
# # from agno.agent import Agent
# # from agno.models.openai import OpenAIChat
# # from shared_state import db, GOOGLE_API_KEY
# # from agno.tools.calcom import CalComTools
# # from agno.tools.googlecalendar import GoogleCalendarTools
# # from agno.tools.todoist import TodoistTools
# # from agno.tools.email import EmailTools
# # from agno.models.google import Gemini
# # # import your scheduling / calendar tools here

# # def store_study_session(session_state, subject: str, duration: int, notes: str) -> str:
# #     if "study_sessions" not in session_state:
# #         session_state["study_sessions"] = []
# #     session_state["study_sessions"].append({
# #         "subject": subject,
# #         "duration": duration,
# #         "notes": notes,
# #         "timestamp": datetime.now().isoformat(),
# #         "agent": "calendar"
# #     })
# #     return f"Stored study session: {subject} for {duration} minutes"

# # def get_study_progress(session_state) -> str:
# #     sessions = session_state.get("study_sessions", [])
# #     if not sessions:
# #         return "No study sessions recorded yet"
# #     total_time = sum(s["duration"] for s in sessions)
# #     subjects = list(set(s["subject"] for s in sessions))
# #     return f"Total study time: {total_time} minutes across subjects: {', '.join(subjects)}"

# # def create_calendar_agent():
# #     return Agent(
# #         name="CalendarAgent",
# #         model=Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY),
# #         tools=[
# #             CalComTools(),
# #             GoogleCalendarTools(),
# #             store_study_session,
# #             get_study_progress
# #         ],
# #         instructions=[
# #             "You are the scheduling specialist. Store study sessions with store_study_session.",
# #             "Query progress with get_study_progress before scheduling new sessions.",
# #             "Coordinate sessions with other agents."
# #         ],
# #         db=db,
# #         enable_user_memories=True
# #     )


# # agents/calendar_agent.py
# from agno.agent import Agent
# from agno.tools.calcom import CalComTools
# from agno.tools.googlecalendar import GoogleCalendarTools
# from agno.tools.todoist import TodoistTools
# from agno.tools.email import EmailTools
# from shared_state import GOOGLE_API_KEY
# from tools.hybrid_tools import *
# from config.database import agno_db
# from agno.models.google import Gemini

# calendar_agent = Agent(
#     name="Hybrid Calendar & Scheduling Agent",
#     model=Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY),
#     tools=[
#         # External calendar tools
#         # CalComTools(),
#         GoogleCalendarTools(),
#         # TodoistTools(),
#         EmailTools(),
        
#         # Hybrid storage tools
#         store_study_session_hybrid,
#         get_comprehensive_progress,
#         check_java_service_health
#     ],
#     db=agno_db,
#     enable_user_memories=True,
#     instructions=[
#         "You manage scheduling using external tools AND hybrid storage:",
#         "• Use Google Calendar/Cal.com for actual scheduling",
#         "• Store session data in both Agno session state and Java service",
#         "• Check Java service health before storing important data",
#         "• Provide comprehensive progress reports from all sources"
#     ]
# )


# agents/calendar_agent.py
# from agno.agent import Agent
# from agno.models.google import Gemini
# from agno.tools.calculator import CalculatorTools
# from tools.hybrid_tools import *
# from config.config import GOOGLE_API_KEY

# from config.database import agno_db
# from tools.hybrid_tools import (
#     check_java_service_health,
#     store_study_session_hybrid,
#     get_comprehensive_progress
# )

# calendar_agent = Agent(
#     name="Calendar & Scheduling Agent",
#     model=Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY),
#     tools=[
#         CalculatorTools(),  # Simple tool to test
#         check_java_service_health,
#         store_study_session_hybrid,
#         get_comprehensive_progress
#     ],
#     db=agno_db,
#     enable_user_memories=True,
#     instructions=[
#         "You are a scheduling specialist for study planning.",
#         "Help users plan study sessions and track progress.",
#         "Always check Java service health before storing important data.",
#         "Store study sessions in both local session and Java service."
#     ]
# )


from agno.agent import Agent
from agno.models.google import Gemini
from tools.calendar_tools import schedule_session, get_schedule
from config.config import GOOGLE_API_KEY
from config.database import agno_db
from agno.tools.calculator import CalculatorTools

calendar_agent = Agent(
    name="CalendarAgent",
    model=Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY),
    tools=[
        CalculatorTools(),
        schedule_session,
        get_schedule
    ],
    db=agno_db,
    instructions=["Schedule study sessions and track calendar."],
    enable_user_memories=True,
)
