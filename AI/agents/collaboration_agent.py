from agno.tools.calculator import CalculatorTools
from agno.tools.slack import SlackTools
from agno.tools.discord import DiscordTools
from agno.tools.eleven_labs import ElevenLabsTools
from agno.tools.user_control_flow import UserControlFlowTools
from agno.models.google import Gemini
from agno.agent import Agent

from config import GOOGLE_API_KEY

collaboration_agent = Agent(
    name="Communication & Collaboration Agent",
    model=Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY),
    tools=[
        CalculatorTools(),
        SlackTools(),              # Study group coordination
        DiscordTools(),            # Virtual study sessions
        ElevenLabsTools(),         # Audio summaries and materials
        UserControlFlowTools()     # Interactive quizzes and assessments
    ],
    instructions=[
        "You are a collaboration and communication specialist for study groups.",
        "Coordinate study groups, facilitate virtual sessions, and create interactive content.",
        "Handle mathematical calculations and generate audio study materials.",
        "Create interactive quizzes and assessments with user feedback loops."
    ]
)