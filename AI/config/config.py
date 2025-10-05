import os
import google.generativeai as genai

from dotenv import load_dotenv
load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
DISCORD_BOT_TOKEN = os.getenv("DISCORD_BOT_TOKEN")
GITHUB_ACCESS_TOKEN = os.getenv("GITHUB_ACCESS_TOKEN")
JAVA_SERVICE_URL = os.getenv("JAVA_SERVICE_URL")
genai.configure(api_key=GOOGLE_API_KEY) 

__all__ = ["genai", "GOOGLE_API_KEY"]
