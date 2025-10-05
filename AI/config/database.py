from agno.db.postgres import PostgresDb  # Use PostgresDb instead
from agno.knowledge import Knowledge
from agno.vectordb.lancedb import LanceDb
from agno.knowledge.embedder.google import GeminiEmbedder
from .config import GOOGLE_API_KEY


agno_db = PostgresDb(
    db_url="postgresql://postgres:root@localhost:5432/study_planner_db",
    session_table="sessions",
    memory_table="agno_memories", 
    knowledge_table="knowledge_contents"
)


study_knowledge = Knowledge(
    name="Study Planner Knowledge Base",
    vector_db=LanceDb(
        uri="tmp/study_lancedb", 
        table_name="study_materials",
        embedder=GeminiEmbedder(api_key=GOOGLE_API_KEY)
        ),
    contents_db=agno_db,
)
