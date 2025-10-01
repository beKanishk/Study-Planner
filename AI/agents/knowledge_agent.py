# from agno.tools.knowledge import KnowledgeTools
# from agno.tools.reasoning import ReasoningTools
# from agno.tools.memory import MemoryTools
# from agno.tools.mem0 import Mem0Tools
# from agno.tools.python import PythonTools
# from agno.tools.visualization import VisualizationTools
# from agno.models.google import Gemini
# from agno.agent import Agent

# from config import GOOGLE_API_KEY

# knowledge_agent = Agent(
#     name="Knowledge & Memory Agent",
#     model=Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY),
#     tools=[
#         KnowledgeTools(),         # Search and analyze knowledge bases
#         ReasoningTools(),         # Structured thinking and problem-solving
#         MemoryTools(),           # Store study notes and progress
#         Mem0Tools(),             # Advanced memory management
#         PythonTools(),           # Create concept maps with NetworkX
#         VisualizationTools()     # Visualize relationships and progress
#     ],
#     instructions=[
#         "You are a knowledge and memory specialist for learning.",
#         "Store, retrieve, and connect study information using knowledge and memory tools.",
#         "Create concept maps and visualizations using Python and visualization tools.",
#         "Provide structured reasoning and problem-solving assistance."
#     ]
# )


# from datetime import datetime
# from agno.agent import Agent
# from agno.models.openai import OpenAIChat
# from shared_state import db, study_knowledge, GOOGLE_API_KEY

# def store_study_concepts(session_state, concept: str, subject: str, definition: str) -> str:
#     if "concepts" not in session_state:
#         session_state["concepts"] = []
#     session_state["concepts"].append({
#         "concept": concept,
#         "subject": subject,
#         "definition": definition,
#         "timestamp": datetime.now().isoformat(),
#         "agent": "knowledge"
#     })
#     return f"Stored concept: {concept} for {subject}"

# def get_related_concepts(session_state, subject: str) -> str:
#     concepts = session_state.get("concepts", [])
#     related = [c for c in concepts if c["subject"].lower() == subject.lower()]
#     if not related:
#         return f"No concepts found for {subject}"
#     return f"Found {len(related)} concepts for {subject}: " + "; ".join(c["concept"] for c in related)

# def create_knowledge_agent():
#     return Agent(
#         name="KnowledgeAgent",
#         model=OpenAIChat(id="gpt-4"),
#         tools=[
#             store_study_concepts,
#             get_related_concepts
#         ],
#         knowledge=study_knowledge,
#         instructions=[
#             "You manage the knowledge base and store/retrieve concepts.",
#             "Store using store_study_concepts. Access with get_related_concepts."
#         ],
#         db=db,
#         enable_user_memories=True
#     )


# agents/knowledge_agent.py
from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.knowledge import KnowledgeTools
from agno.tools.reasoning import ReasoningTools
from agno.tools.memory import MemoryTools
from config.database import agno_db, study_knowledge
from tools.hybrid_tools import *
from config.config import GOOGLE_API_KEY

knowledge_agent = Agent(
    name="Hybrid Knowledge & Memory Agent",
    model=Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY),
    tools=[
        # Agno built-in tools
        KnowledgeTools(knowledge=study_knowledge),
        ReasoningTools(),
        MemoryTools(db=agno_db),
        
        # Java microservice tools
        store_memory_java,
        retrieve_memories_java,
        check_java_service_health,
        
        # Hybrid tools
        get_comprehensive_progress
    ],
    knowledge=study_knowledge,  # Uses Agno knowledge base
    db=agno_db,                # Uses Agno database
    enable_user_memories=True, # Uses Agno memory system
    instructions=[
        "You manage knowledge using BOTH Agno systems and Java microservice:",
        "• Use Agno Knowledge Tools for semantic search and concept mapping",
        "• Use Java microservice for persistent user-specific memories", 
        "• Always check Java service health before critical operations",
        "• Store important concepts in both systems for redundancy",
        "• Retrieve from both sources to provide comprehensive responses"
    ]
)