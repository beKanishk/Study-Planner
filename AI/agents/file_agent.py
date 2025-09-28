from agno.tools.file import FileTools
from agno.tools.csv_tools import CSVTools
from agno.tools.visualization import VisualizationTools
from agno.tools.pandas import PandasTools
from agno.tools.python import PythonTools
from agno.models.google import Gemini
from agno.agent import Agent

from config import GOOGLE_API_KEY

file_agent = Agent(
    name="File Management & Analytics Agent", 
    model=Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY),
    tools=[
        FileTools(),
        CSVTools(),
        VisualizationTools(),  # Progress charts and graphs
        PandasTools(),         # Data analysis for study metrics
        PythonTools()          # Generate practice problems and quizzes
    ],
    instructions=[
        "You specialize in organizing study materials and analyzing performance data.",
        "Create visualizations for study progress, grade trends, and time allocation.",
        "Process and analyze study performance data using pandas and CSV tools.",
        "Generate practice problems, quizzes, and coding exercises using Python."
    ]
)