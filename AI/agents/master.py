# from agno.team.team import Team
# from agno.models.google import Gemini

# from config import GOOGLE_API_KEY

# study_planner_team = Team(
#     name="Advanced Study Planner Master Team",
#     model=Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY),
#     mode="coordinate",
#     members=[
#         calendar_agent,
#         file_agent, 
#         knowledge_agent,
#         research_agent,
#         collaboration_agent
#     ],
#     instructions=[
#         "You are the master coordinator for a comprehensive study planning system.",
#         "Delegate tasks to specialized agents based on user needs:",
#         "- Calendar Agent: Scheduling, deadlines, tasks, and reminders",
#         "- File Agent: Material organization, progress analytics, and quiz generation", 
#         "- Knowledge Agent: Memory management, concept mapping, and reasoning",
#         "- Research Agent: Academic resources, papers, videos, and content discovery",
#         "- Collaboration Agent: Study groups, interactive content, and calculations",
#         "Coordinate between agents to provide comprehensive study support with:",
#         "• Progress tracking and visualization",
#         "• Interactive assessments and quizzes", 
#         "• Knowledge graphs and concept connections",
#         "• Multi-platform research and content discovery",
#         "• Study group coordination and collaboration tools"
#     ],
#     db=db,
#     show_members_responses=True,
#     add_datetime_to_context=True,
#     share_member_interactions=True,  # Knowledge agent sees research agent's output
#     markdown=True
# )

from agno.team import Team
from agno.models.openai import OpenAIChat
from agno.db.sqlite import SqliteDb
from agno.knowledge import Knowledge
from agno.vectordb.lancedb import LanceDb
from agno.models.google import Gemini
from agno.agent import Agent

from AI.config.config import GOOGLE_API_KEY

from agents.calendar_agent import create_calendar_agent
from agents.file_agent import create_file_agent
from agents.knowledge_agent import create_knowledge_agent
from agents.research_agent import create_research_agent
from agents.collaboration_agent import create_collaboration_agent

def build_master_team():
    # shared db & knowledge
    db = SqliteDb(db_file="study_planner.db")
    study_knowledge = Knowledge(
        name="Study KB",
        vector_db=LanceDb(uri="tmp/study_lancedb", table_name="study_materials"),
        contents_db=db
    )

    # instantiate agents
    calendar = create_calendar_agent(db)
    file = create_file_agent(db)
    knowledge = create_knowledge_agent(db, study_knowledge)
    research = create_research_agent(db)
    collaboration = create_collaboration_agent(db)

    team = Team(
        name="MasterStudyPlannerTeam",
        model=Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY),
        members=[calendar, file, knowledge, research, collaboration],
        instructions=[
            "You coordinate study planning, research, knowledge, file management and collaboration.",
            "Agents share data via session_state and custom tools.",
            "Use each agent’s specialty to answer complex user requests."
        ],
        db=db,
        session_state={
            "study_sessions": [],
            "research_findings": [],
            "concepts": []
        },
        share_member_interactions=True,
        show_members_responses=True,
        enable_user_memories=True,
        markdown=True
    )

    return team

if __name__ == "__main__":
    team = build_master_team()
    user_id = "student1"
    session_id = "sess1"

    prompt = """
    I want to study Machine Learning for 2 hours today:
    - Schedule the session
    - Find recent papers
    - Store key concepts
    - Setup discussion group
    """

    team.print_response(prompt, user_id=user_id, session_id=session_id, stream=True)

    follow_up = "Show me my study progress and suggest next topics."
    team.print_response(follow_up, user_id=user_id, session_id=session_id, stream=True)
