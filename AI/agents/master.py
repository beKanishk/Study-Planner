from agno.team.team import Team
from agno.models.google import Gemini

from config import GOOGLE_API_KEY

study_planner_team = Team(
    name="Advanced Study Planner Master Team",
    model=Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY),
    mode="coordinate",
    members=[
        calendar_agent,
        file_agent, 
        knowledge_agent,
        research_agent,
        collaboration_agent
    ],
    instructions=[
        "You are the master coordinator for a comprehensive study planning system.",
        "Delegate tasks to specialized agents based on user needs:",
        "- Calendar Agent: Scheduling, deadlines, tasks, and reminders",
        "- File Agent: Material organization, progress analytics, and quiz generation", 
        "- Knowledge Agent: Memory management, concept mapping, and reasoning",
        "- Research Agent: Academic resources, papers, videos, and content discovery",
        "- Collaboration Agent: Study groups, interactive content, and calculations",
        "Coordinate between agents to provide comprehensive study support with:",
        "• Progress tracking and visualization",
        "• Interactive assessments and quizzes", 
        "• Knowledge graphs and concept connections",
        "• Multi-platform research and content discovery",
        "• Study group coordination and collaboration tools"
    ],
    db=db,
    show_members_responses=True,
    add_datetime_to_context=True,
    markdown=True
)