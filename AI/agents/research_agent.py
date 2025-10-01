# from agno.tools.duckduckgo import DuckDuckGoTools
# from agno.tools.wikipedia import WikipediaTools
# from agno.tools.arxiv import ArxivTools
# from agno.tools.pubmed import PubmedTools
# from agno.tools.youtube import YouTubeTools
# from agno.tools.jina_reader import JinaReaderTools
# from agno.models.google import Gemini
# from agno.agent import Agent

# from config import GOOGLE_API_KEY

# research_agent = Agent(
#     name="Research & Content Agent",
#     model=Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY),
#     tools=[
#         DuckDuckGoTools(),
#         WikipediaTools(), 
#         ArxivTools(),
#         PubmedTools(),        # Medical/scientific research
#         YouTubeTools(),       # Educational videos
#         JinaReaderTools()     # Enhanced document processing
#     ],
#     instructions=[
#         "You are a comprehensive research specialist for academic content.",
#         "Find educational resources, research papers, videos, and reference materials.",
#         "Search across multiple academic databases and platforms.",
#         "Process and extract clean content from various web resources."
#     ]
# )


# agents/research_agent.py
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.wikipedia import WikipediaTools
from agno.tools.arxiv import ArxivTools
from agno.tools.pubmed import PubmedTools
from agno.tools.youtube import YouTubeTools
from agno.tools.jina import JinaReaderTools
from agno.models.google import Gemini
from agno.agent import Agent

from config.config import GOOGLE_API_KEY
from config.database import agno_db
from tools.hybrid_tools import (
    store_memory_java,
    retrieve_memories_java,
    check_java_service_health,
    get_comprehensive_progress
)
# tools/research_tools.py
import requests
from datetime import datetime
from typing import List, Dict, Any, Optional
import os

JAVA_SERVICE_URL: str = os.getenv("JAVA_SERVICE_URL", "http://localhost:8082/api/memory")

def store_research_findings_hybrid(
    session_state: Dict[str, Any],
    user_id: str,
    topic: str,
    sources: List[str],
    summary: str
) -> str:
    """Store research findings in both session state and Java service."""
    research_data: Dict[str, Any] = {
        "topic": topic,
        "sources": sources,
        "summary": summary,
        "timestamp": datetime.now().isoformat(),
        "agent": "research"
    }

    # Cache in session state
    session_state.setdefault("research_findings", []).append(research_data)

    # Store in Java service
    try:
        java_content = f"Research on {topic}: {summary}. Sources: {', '.join(sources[:3])}"
        response = requests.post(
            f"{JAVA_SERVICE_URL}/store",
            params={"userId": user_id},
            json=java_content,
            timeout=10
        )
        if response.status_code == 200:
            return f"🔬 Research findings stored in both systems: {topic} ({len(sources)} sources)"
        return f"🔬 Research stored in Agno session (Java error: {response.status_code})"
    except Exception:
        return f"🔬 Research stored in Agno session (Java unavailable): {topic}"


def get_research_history(
    session_state: Dict[str, Any],
    user_id: str,
    topic: Optional[str] = None
) -> str:
    """Get research history from session state and cached Java service data."""
    agno_findings: List[Dict[str, Any]] = session_state.get("research_findings", [])
    if topic:
        agno_findings = [f for f in agno_findings if topic.lower() in f["topic"].lower()]

    java_memories: List[Dict[str, Any]] = session_state.get("java_memories", [])
    research_memories = [m for m in java_memories if "research" in m.get("content", "").lower()]
    if topic:
        research_memories = [m for m in research_memories if topic.lower() in m.get("content", "").lower()]

    report = f"""
📚 **RESEARCH HISTORY** {f"for '{topic}'" if topic else ""}
🔹 Agno Findings: {len(agno_findings)} sessions
🔹 Java Memories: {len(research_memories)} records
"""
    if agno_findings:
        recent_topics = [f["topic"] for f in agno_findings[-3:]]
        report += f"🔹 Recent Topics: {', '.join(recent_topics)}\n"
    return report


research_agent = Agent(
    name="Hybrid Research & Content Agent",
    model=Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY),
    tools=[
        # External research tools
        DuckDuckGoTools(),
        WikipediaTools(), 
        ArxivTools(),
        PubmedTools(),        # Medical/scientific research
        YouTubeTools(),       # Educational videos
        JinaReaderTools(),    # Enhanced document processing
        
        # Java microservice tools
        store_memory_java,
        retrieve_memories_java,
        check_java_service_health,
        
        # Hybrid research tools
        store_research_findings_hybrid,
        get_research_history,
        get_comprehensive_progress
    ],
    
    # Agno database integration
    db=agno_db,
    enable_user_memories=True,
    
    instructions=[
        "🔬 **HYBRID RESEARCH & CONTENT SPECIALIST**",
        "",
        "**RESEARCH CAPABILITIES:**",
        "• Search across DuckDuckGo, Wikipedia, ArXiv, PubMed, YouTube",
        "• Process documents with Jina Reader for clean content extraction",
        "• Find educational resources, research papers, and reference materials",
        "",
        "**HYBRID STORAGE STRATEGY:**",
        "• Store research findings in both Agno session state and Java service",
        "• Use session state for immediate team coordination",
        "• Use Java service for persistent user research history",
        "• Always check Java service health before critical research storage",
        "",
        "**WORKFLOW:**",
        "1. Check Java service health at start of research sessions",
        "2. Conduct comprehensive research across all platforms",
        "3. Store findings in both systems using store_research_findings_hybrid",
        "4. Provide research history from all sources when requested",
        "5. Share findings with other agents via session state",
        "",
        "**INTEGRATION WITH OTHER AGENTS:**",
        "• Share research findings with Knowledge Agent for concept storage",
        "• Coordinate with Calendar Agent for research session scheduling",
        "• Provide comprehensive research reports combining all data sources"
    ]
)

# Export for team integration
__all__ = ['research_agent']