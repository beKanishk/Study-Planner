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