# from agno.tools.calculator import CalculatorTools
# from agno.tools.slack import SlackTools
# from agno.tools.discord import DiscordTools
# from agno.tools.eleven_labs import ElevenLabsTools
# from agno.tools.user_control_flow import UserControlFlowTools
# from agno.models.google import Gemini
# from agno.agent import Agent

# from AI.config.config import GOOGLE_API_KEY

# collaboration_agent = Agent(
#     name="Communication & Collaboration Agent",
#     model=Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY),
#     tools=[
#         CalculatorTools(),
#         SlackTools(),              # Study group coordination
#         DiscordTools(),            # Virtual study sessions
#         ElevenLabsTools(),         # Audio summaries and materials
#         UserControlFlowTools()     # Interactive quizzes and assessments
#     ],
#     instructions=[
#         "You are a collaboration and communication specialist for study groups.",
#         "Coordinate study groups, facilitate virtual sessions, and create interactive content.",
#         "Handle mathematical calculations and generate audio study materials.",
#         "Create interactive quizzes and assessments with user feedback loops."
#     ]
# )

# agents/collaboration_agent.py
from agno.tools.calculator import CalculatorTools
from agno.tools.slack import SlackTools
from agno.tools.discord import DiscordTools
from agno.tools.eleven_labs import ElevenLabsTools
from agno.tools.user_control_flow import UserControlFlowTools
from agno.models.google import Gemini
from agno.agent import Agent

from AI.config.config import GOOGLE_API_KEY
from config.database import agno_db
from tools.hybrid_tools import (
    store_memory_java,
    retrieve_memories_java,
    check_java_service_health,
    get_comprehensive_progress
)

# Additional hybrid tools for collaboration agent
def store_collaboration_session_hybrid(session_state, user_id: str, session_type: str, participants: list, summary: str) -> str:
    """Store collaboration session in both session state and Java service."""
    import requests
    from datetime import datetime
    
    collaboration_data = {
        "session_type": session_type,
        "participants": participants,
        "summary": summary,
        "timestamp": datetime.now().isoformat(),
        "agent": "collaboration"
    }
    
    # Store in session state for immediate team access
    if "collaboration_sessions" not in session_state:
        session_state["collaboration_sessions"] = []
    session_state["collaboration_sessions"].append(collaboration_data)
    
    # Store in Java service for persistence
    try:
        java_content = f"Collaboration Session - {session_type}: {len(participants)} participants. Summary: {summary}"
        response = requests.post(
            "http://localhost:8080/store",
            params={"userId": user_id},
            json=java_content,
            timeout=10
        )
        
        if response.status_code == 200:
            return f"🤝 Collaboration session stored in both systems: {session_type} with {len(participants)} participants"
        else:
            return f"🤝 Session stored in Agno (Java service error): {session_type}"
    except:
        return f"🤝 Session stored in Agno (Java service unavailable): {session_type}"

def get_collaboration_history(session_state, user_id: str) -> str:
    """Get collaboration history from both session state and Java service."""
    # Get from session state
    agno_sessions = session_state.get("collaboration_sessions", [])
    
    # Get from Java service cache
    java_memories = session_state.get("java_memories", [])
    collab_memories = [m for m in java_memories if "collaboration" in m.get("content", "").lower()]
    
    report = f"""
🤝 **COLLABORATION HISTORY**
🔹 Agno Sessions: {len(agno_sessions)} collaboration sessions
🔹 Java Memories: {len(collab_memories)} stored collaboration memories
"""
    
    if agno_sessions:
        recent_types = [s["session_type"] for s in agno_sessions[-3:]]
        total_participants = sum(len(s.get("participants", [])) for s in agno_sessions)
        report += f"🔹 Recent Sessions: {', '.join(recent_types)}\n"
        report += f"🔹 Total Participants Engaged: {total_participants}\n"
    
    return report

def create_interactive_quiz_hybrid(session_state, user_id: str, topic: str, difficulty: str) -> str:
    """Create interactive quiz and store in both systems."""
    # Get related concepts from session state for quiz creation
    concepts = session_state.get("concepts", [])
    research_findings = session_state.get("research_findings", [])
    
    # Filter relevant content for quiz
    relevant_concepts = [c for c in concepts if topic.lower() in c.get("subject", "").lower()]
    relevant_research = [r for r in research_findings if topic.lower() in r.get("topic", "").lower()]
    
    quiz_data = {
        "topic": topic,
        "difficulty": difficulty,
        "concepts_used": len(relevant_concepts),
        "research_used": len(relevant_research),
        "timestamp": datetime.now().isoformat()
    }
    
    # Store quiz session info
    if "interactive_quizzes" not in session_state:
        session_state["interactive_quizzes"] = []
    session_state["interactive_quizzes"].append(quiz_data)
    
    # Store in Java service
    try:
        java_content = f"Interactive Quiz Created - {topic} ({difficulty}): Used {len(relevant_concepts)} concepts and {len(relevant_research)} research findings"
        requests.post(
            "http://localhost:8080/store",
            params={"userId": user_id},
            json=java_content,
            timeout=10
        )
    except:
        pass  # Continue even if Java service fails
    
    return f"🎯 Interactive quiz created for {topic} ({difficulty} level) using {len(relevant_concepts)} concepts and {len(relevant_research)} research sources"

collaboration_agent = Agent(
    name="Hybrid Communication & Collaboration Agent",
    model=Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY),
    tools=[
        # External collaboration tools
        CalculatorTools(),
        SlackTools(),              # Study group coordination
        DiscordTools(),            # Virtual study sessions
        ElevenLabsTools(),         # Audio summaries and materials
        UserControlFlowTools(),    # Interactive quizzes and assessments
        
        # Java microservice tools
        store_memory_java,
        retrieve_memories_java,
        check_java_service_health,
        
        # Hybrid collaboration tools
        store_collaboration_session_hybrid,
        get_collaboration_history,
        create_interactive_quiz_hybrid,
        get_comprehensive_progress
    ],
    
    # Agno database integration
    db=agno_db,
    enable_user_memories=True,
    
    instructions=[
        "🤝 **HYBRID COMMUNICATION & COLLABORATION SPECIALIST**",
        "",
        "**COLLABORATION CAPABILITIES:**",
        "• Coordinate study groups via Slack and Discord",
        "• Create interactive quizzes and assessments with user feedback loops",
        "• Generate audio summaries and study materials with ElevenLabs",
        "• Handle mathematical calculations for STEM subjects",
        "",
        "**HYBRID STORAGE STRATEGY:**",
        "• Store collaboration sessions in both Agno session state and Java service",
        "• Use session state for immediate team coordination and data sharing",
        "• Use Java service for persistent user collaboration history",
        "• Always check Java service health before critical operations",
        "",
        "**INTELLIGENT CONTENT CREATION:**",
        "• Create quizzes using concepts from Knowledge Agent and research from Research Agent",
        "• Access study progress from Calendar Agent for personalized content",
        "• Generate audio materials based on user's learning history",
        "• Coordinate virtual sessions based on comprehensive user data",
        "",
        "**WORKFLOW:**",
        "1. Check Java service health at start of collaboration sessions",
        "2. Access shared data from other agents via session state",
        "3. Create personalized interactive content using all available data",
        "4. Store collaboration activities in both systems",
        "5. Facilitate study groups using comprehensive user profiles",
        "",
        "**INTEGRATION WITH OTHER AGENTS:**",
        "• Use concepts from Knowledge Agent for quiz creation",
        "• Access research findings from Research Agent for content",
        "• Coordinate with Calendar Agent for session scheduling",
        "• Share collaboration data with File Agent for analytics"
    ]
)

# Export for team integration
__all__ = ['collaboration_agent']