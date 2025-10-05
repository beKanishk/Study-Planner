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
        DuckDuckGoTools(),
        ArxivTools(),
        PubmedTools(),
        YouTubeTools(),
        JinaReaderTools(),
        store_memory_java,
        retrieve_memories_java,
        check_java_service_health,
        store_research_findings_hybrid,
        get_research_history,
        get_comprehensive_progress
    ],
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
        "**FAILOVER STRATEGY:**",
        "• If any tool fails, retry with DuckDuckGo or ArXiv immediately.",
        "• If PubMed fails, use ArXiv or DuckDuckGo as backup.",
        "• Always attempt to fetch at least one YouTube video relevant to the topic.",
        "• If all tools fail, use cached Java/Agno research history instead.",
        "",
        "**WORKFLOW:**",
        "1. Always check Java service health first.",
        "2. Use multiple tools (Wikipedia + DuckDuckGo + ArXiv + YouTube) before responding.",
        "3. Do not stop after the first tool. Aggregate results across tools.",
        "4. Always include at least one link to a YouTube explainer video if possible.",
        "5. Store findings in both systems with store_research_findings_hybrid.",
        "6. If nothing new is found, summarize previous cached research history instead.",
        "",
        "**INTEGRATION WITH OTHER AGENTS:**",
        "• Share findings with Knowledge Agent for concept storage",
        "• Work with Calendar Agent for scheduling study sessions",
        "• Provide comprehensive study resources for Collaboration Agent"
    ]
)



# # Export for team integration
# __all__ = ['research_agent']