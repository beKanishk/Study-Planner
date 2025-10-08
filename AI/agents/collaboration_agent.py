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
        "You manage collaboration, quizzes, sessions and can also perform calculations.",
        "Use Slack and Discord to coordinate study groups and virtual sessions.",
    ],
    enable_user_memories=True,
)


