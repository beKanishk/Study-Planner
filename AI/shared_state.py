from agno.db.sqlite import SqliteDb
from agno.knowledge import Knowledge
from agno.vectordb.lancedb import LanceDb
import os

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Shared DB for agents
db = SqliteDb(db_file="study_planner.db")

# Shared Knowledge Base
study_knowledge = Knowledge(
    name="StudyPlannerKB",
    vector_db=LanceDb(uri="tmp/study_lancedb", table_name="study_materials"),
    contents_db=db
)
