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
    store_member_responses=True,
    
    instructions=[
        "🎯 **HYBRID STUDY PLANNER SYSTEM**",
        "",
        "**DATA ARCHITECTURE:**",
        "• Agno DB: Sessions, coordination, knowledge base, local memories",
        "• Java Service: Persistent user memories, custom business logic",
        "• Session State: Real-time data sharing between agents",
        "",
        "**AGENT COORDINATION:**",
        "• If user want to study any subject, always generate a study plan first and then generate content using that plan and use that content to create flashcards, notes, summaries etc. For all these use research agent.",
        "• Calendar Agent: To schedule and manage study sessions",
        "• Knowledge Agent: Uses Agno knowledge + Java memories",
        "• For content generation and research, use research agent",
        "• For content sharing, meeting and collaboration, use collaboration agent",
        "• All agents check Java service health before critical operations",
        "• Create txt file only if ask by user otherwise store data in both systems and return the response as a text response",
        "",
        "**WORKFLOW:**",
        "1. Check Java service health at start of complex operations",
        "2. Store critical data in both systems for redundancy", 
        "3. Use session state for immediate agent coordination",
        "4. Provide comprehensive reports from all data sources"
    ]
)
