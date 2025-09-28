from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.wikipedia import WikipediaTools
from agno.tools.arxiv import ArxivTools
from agno.tools.pubmed import PubmedTools
from agno.tools.youtube import YouTubeTools
from agno.tools.jina_reader import JinaReaderTools
from agno.models.google import Gemini
from agno.agent import Agent

from config import GOOGLE_API_KEY

research_agent = Agent(
    name="Research & Content Agent",
    model=Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY),
    tools=[
        DuckDuckGoTools(),
        WikipediaTools(), 
        ArxivTools(),
        PubmedTools(),        # Medical/scientific research
        YouTubeTools(),       # Educational videos
        JinaReaderTools()     # Enhanced document processing
    ],
    instructions=[
        "You are a comprehensive research specialist for academic content.",
        "Find educational resources, research papers, videos, and reference materials.",
        "Search across multiple academic databases and platforms.",
        "Process and extract clean content from various web resources."
    ]
)