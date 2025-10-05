from agno.agent import Agent
from agno.models.google import Gemini
from tools.collab_tools import store_collab, get_collab_history
from config.config import GOOGLE_API_KEY, DISCORD_BOT_TOKEN
from config.database import agno_db
from agno.tools.calculator import CalculatorTools
from agno.tools.user_control_flow import UserControlFlowTools
from agno.tools.eleven_labs import ElevenLabsTools
from agno.tools.slack import SlackTools
from agno.tools.discord import DiscordTools


collaboration_agent = Agent(
    name="CollaborationAgent",
    model=Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY),
    tools=[
        DiscordTools(
            bot_token=DISCORD_BOT_TOKEN,
            enable_send_message=True,
            enable_get_channel_messages=True,
            enable_get_channel_info=True,
            enable_list_channels=True,
            enable_delete_message=True,
        ),
        CalculatorTools(),
        SlackTools(),
        UserControlFlowTools(),
        ElevenLabsTools(),
        store_collab,
        get_collab_history
    ],
    db=agno_db,
    instructions=[
        "You manage collaboration, quizzes, sessions."
    ],
    enable_user_memories=True,
)


# # agents/collaboration_agent.py
# from agno.tools.calculator import CalculatorTools
# from agno.tools.slack import SlackTools
# from agno.tools.discord import DiscordTools
# from agno.tools.eleven_labs import ElevenLabsTools
# from agno.tools.user_control_flow import UserControlFlowTools
# from agno.models.google import Gemini
# from agno.agent import Agent

# from config.config import GOOGLE_API_KEY
# from config.database import agno_db
# from tools.hybrid_tools import (
#     store_memory_java,
#     retrieve_memories_java,
#     check_java_service_health,
#     get_comprehensive_progress
# )


# # tools/collaboration_tools.py
# import requests
# from datetime import datetime
# from typing import List, Dict, Any
# import os

# JAVA_SERVICE_URL: str = os.getenv("JAVA_SERVICE_URL", "http://localhost:8082/api/memory")

# def store_collaboration_session_hybrid(
#     session_state: Dict[str, Any],
#     user_id: str,
#     session_type: str,
#     participants: List[str],
#     summary: str
# ) -> str:
#     """Store collaboration session in both session state and Java service."""
#     collab_data: Dict[str, Any] = {
#         "session_type": session_type,
#         "participants": participants,
#         "summary": summary,
#         "timestamp": datetime.now().isoformat(),
#         "agent": "collaboration"
#     }

#     session_state.setdefault("collaboration_sessions", []).append(collab_data)

#     try:
#         java_content = f"Collaboration Session - {session_type}: {len(participants)} participants. Summary: {summary}"
#         response = requests.post(
#             f"{JAVA_SERVICE_URL}/store",
#             params={"userId": user_id},
#             json=java_content,
#             timeout=10
#         )
#         if response.status_code == 200:
#             return f"🤝 Collaboration session stored in both systems: {session_type}"
#         return f"🤝 Session stored in Agno (Java error: {response.status_code})"
#     except Exception:
#         return f"🤝 Session stored in Agno (Java unavailable): {session_type}"


# def get_collaboration_history(
#     session_state: Dict[str, Any],
#     user_id: str
# ) -> str:
#     """Get collaboration history from session state and Java service cache."""
#     agno_sessions: List[Dict[str, Any]] = session_state.get("collaboration_sessions", [])
#     java_memories: List[Dict[str, Any]] = session_state.get("java_memories", [])
#     collab_memories = [m for m in java_memories if "collaboration" in m.get("content", "").lower()]

#     report = f"""
# 🤝 **COLLABORATION HISTORY**
# 🔹 Agno Sessions: {len(agno_sessions)} records
# 🔹 Java Memories: {len(collab_memories)} records
# """
#     if agno_sessions:
#         recent_types = [s["session_type"] for s in agno_sessions[-3:]]
#         total_participants = sum(len(s.get("participants", [])) for s in agno_sessions)
#         report += f"🔹 Recent Types: {', '.join(recent_types)}\n"
#         report += f"🔹 Total Participants: {total_participants}\n"
#     return report


# def create_interactive_quiz_hybrid(
#     session_state: Dict[str, Any],
#     user_id: str,
#     topic: str,
#     difficulty: str
# ) -> str:
#     """Create an interactive quiz using research + knowledge and store metadata."""
#     concepts = session_state.get("concepts", [])
#     research_findings = session_state.get("research_findings", [])
#     relevant_concepts = [c for c in concepts if topic.lower() in c.get("subject", "").lower()]
#     relevant_research = [r for r in research_findings if topic.lower() in r.get("topic", "").lower()]

#     quiz_data: Dict[str, Any] = {
#         "topic": topic,
#         "difficulty": difficulty,
#         "concepts_used": len(relevant_concepts),
#         "research_used": len(relevant_research),
#         "timestamp": datetime.now().isoformat()
#     }
#     session_state.setdefault("interactive_quizzes", []).append(quiz_data)

#     try:
#         java_content = f"Interactive Quiz - {topic} ({difficulty}): {len(relevant_concepts)} concepts, {len(relevant_research)} research"
#         requests.post(
#             f"{JAVA_SERVICE_URL}/store",
#             params={"userId": user_id},
#             json=java_content,
#             timeout=10
#         )
#     except Exception:
#         pass

#     return f"🎯 Quiz created for {topic} ({difficulty}) using {len(relevant_concepts)} concepts + {len(relevant_research)} research findings"

# collaboration_agent = Agent(
#     name="Hybrid Communication & Collaboration Agent",
#     model=Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY),
#     tools=[
#         # External collaboration tools
#         CalculatorTools(),
#         SlackTools(),              # Study group coordination
#         # DiscordTools(),            # Virtual study sessions
#         ElevenLabsTools(),         # Audio summaries and materials
#         UserControlFlowTools(),    # Interactive quizzes and assessments
        
#         # Java microservice tools
#         store_memory_java,
#         retrieve_memories_java,
#         check_java_service_health,
        
#         # Hybrid collaboration tools
#         store_collaboration_session_hybrid,
#         get_collaboration_history,
#         create_interactive_quiz_hybrid,
#         get_comprehensive_progress
#     ],
    
#     # Agno database integration
#     db=agno_db,
#     enable_user_memories=True,
    
#     instructions=[
#         "🤝 **HYBRID COMMUNICATION & COLLABORATION SPECIALIST**",
#         "",
#         "**COLLABORATION CAPABILITIES:**",
#         "• Coordinate study groups via Slack and Discord",
#         "• Create interactive quizzes and assessments with user feedback loops",
#         "• Generate audio summaries and study materials with ElevenLabs",
#         "• Handle mathematical calculations for STEM subjects",
#         "",
#         "**HYBRID STORAGE STRATEGY:**",
#         "• Store collaboration sessions in both Agno session state and Java service",
#         "• Use session state for immediate team coordination and data sharing",
#         "• Use Java service for persistent user collaboration history",
#         "• Always check Java service health before critical operations",
#         "",
#         "**INTELLIGENT CONTENT CREATION:**",
#         "• Create quizzes using concepts from Knowledge Agent and research from Research Agent",
#         "• Access study progress from Calendar Agent for personalized content",
#         "• Generate audio materials based on user's learning history",
#         "• Coordinate virtual sessions based on comprehensive user data",
#         "",
#         "**WORKFLOW:**",
#         "1. Check Java service health at start of collaboration sessions",
#         "2. Access shared data from other agents via session state",
#         "3. Create personalized interactive content using all available data",
#         "4. Store collaboration activities in both systems",
#         "5. Facilitate study groups using comprehensive user profiles",
#         "",
#         "**INTEGRATION WITH OTHER AGENTS:**",
#         "• Use concepts from Knowledge Agent for quiz creation",
#         "• Access research findings from Research Agent for content",
#         "• Coordinate with Calendar Agent for session scheduling",
#         "• Share collaboration data with File Agent for analytics"
#     ]
# )
