# main.py
from agno.team import Team
from agno.models.openai import OpenAIChat
from config.database import agno_db
from agents.calendar_agent import calendar_agent
from agents.knowledge_agent import knowledge_agent
from agents.file_agent import file_agent
from agents.research_agent import research_agent
from agents.collaboration_agent import collaboration_agent
from config.config import GOOGLE_API_KEY
from agno.models.google import Gemini

# Master team with hybrid architecture
study_planner_team = Team(
    name="Hybrid Study Planner (Agno + Java)",
    model=Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY),
    members=[
        calendar_agent,
        knowledge_agent,
        file_agent,
        research_agent,
        collaboration_agent
    ],
    
    # Agno database for coordination and sessions
    db=agno_db,
    
    # Session state bridges Agno and Java data
    session_state={
        "study_sessions": [],      # Agno session data
        "java_memories": [],       # Cached Java service data
        "research_findings": [],   # Agno research data
        "concepts": [],           # Agno concept data
        "service_health": {}      # Java service status
    },
    
    # Team coordination features
    share_member_interactions=True,
    show_members_responses=True,
    enable_user_memories=True,
    add_datetime_to_context=True,
    
    instructions=[
        "🎯 **HYBRID STUDY PLANNER SYSTEM**",
        "",
        "**DATA ARCHITECTURE:**",
        "• Agno DB: Sessions, coordination, knowledge base, local memories",
        "• Java Service: Persistent user memories, custom business logic",
        "• Session State: Real-time data sharing between agents",
        "",
        "**AGENT COORDINATION:**",
        "• Calendar Agent: Stores sessions in both Agno and Java",
        "• Knowledge Agent: Uses Agno knowledge + Java memories",
        "• All agents check Java service health before critical operations",
        "",
        "**WORKFLOW:**",
        "1. Check Java service health at start of complex operations",
        "2. Store critical data in both systems for redundancy", 
        "3. Use session state for immediate agent coordination",
        "4. Provide comprehensive reports from all data sources"
    ]
)

# Usage example
# if __name__ == "__main__":
#     user_id = "student_123"
#     session_id = "hybrid_session_001"
    
#     # Complex request using both systems
#     study_planner_team.print_response(
#         f"""I want to study machine learning for 3 hours today. """,
#         user_id=user_id,
#         session_id=session_id,
#         stream=True
#     )


if __name__ == "__main__":
    user_id = "student_123"
    session_id = "hybrid_session_001"

    try:
        study_planner_team.print_response(
            "I want to study machine learning for 3 hours today.",
            user_id=user_id,
            session_id=session_id,
            stream=True
        )
    except AttributeError as e:
        print("⚠️ Agent run_id failure detected:", str(e))
        # Debug which member might be causing it
        # for member in study_planner_team.members:
        #     print(f"-> Checking {member.name}")
        #     try:
        #         result = member.run("health check", user_id=user_id, session_id=session_id)
        #         print(f"{member.name} responded OK: {result}")
        #     except Exception as err:
        #         print(f"{member.name} FAILED: {err}")

    
# if __name__ == "__main__":
#     user_id = "student_123"
#     session_id = "study_session_001"
    
#     # The agent will automatically call your Java service
#     study_planner_team.print_response(
#         f"Machine learning requires understanding of linear algebra and statistics",
#         user_id=user_id,
#         session_id=session_id,
#         stream=True
#     )
    
#     # Retrieve memories from Java service
#     study_planner_team.print_response(
#         f"What concepts have I stored in my memory? My user ID is {user_id}",
#         user_id=user_id,
#         session_id=session_id,
#         stream=True
#     )