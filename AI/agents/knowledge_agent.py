from agno.tools.knowledge import KnowledgeTools
from agno.tools.reasoning import ReasoningTools
from agno.tools.memory import MemoryTools
from agno.tools.mem0 import Mem0Tools
from agno.tools.neo4j import Neo4jTools
from agno.models.google import Gemini
from agno.agent import Agent

from config import GOOGLE_API_KEY

knowledge_agent = Agent(
    name="Knowledge & Memory Agent",
    model=Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY),
    tools=[
        KnowledgeTools(),
        ReasoningTools(),
        MemoryTools(),         # Store study notes and progress
        Mem0Tools(),          # Advanced memory management
        Neo4jTools()          # Knowledge graphs for concept connections
    ],
    instructions=[
        "You are a knowledge and memory specialist for learning.",
        "Store, retrieve, and connect study information using advanced memory systems.",
        "Create knowledge graphs linking concepts and topics for better understanding.",
        "Provide structured reasoning and problem-solving assistance."
    ]
)