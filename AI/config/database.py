# # config/database.py
# from agno.db.mongo import MongoDb
# from agno.knowledge import Knowledge
# from agno.vectordb.lancedb import LanceDb

# # Agno database for sessions, coordination, and local storage
# agno_db = MongoDb(
#     db_file="study_planner.db",
#     session_table="sessions",
#     memory_table="agno_memories", 
#     knowledge_table="knowledge_contents"
# )

# # Knowledge base using Agno DB
# study_knowledge = Knowledge(
#     name="Study Planner Knowledge Base",
#     vector_db=LanceDb(uri="tmp/study_lancedb", table_name="study_materials"),
#     contents_db=agno_db
# )

# # Java microservice configuration
# JAVA_SERVICE_URL = "http://localhost:8082/api/memory"


# config/database.py
from agno.db.postgres import PostgresDb  # Use PostgresDb instead
from agno.knowledge import Knowledge
from agno.vectordb.lancedb import LanceDb

# Option 1: Use PostgresDb (Recommended)
agno_db = PostgresDb(
    db_url="postgresql://postgres:root@localhost:5432/study_planner_db",
    session_table="sessions",
    memory_table="agno_memories", 
    knowledge_table="knowledge_contents"
)

# Option 2: If you want SQLite instead
# from agno.db.sqlite import SqliteDb
# agno_db = SqliteDb(
#     db_file="study_planner.db",
#     session_table="sessions",
#     memory_table="agno_memories", 
#     knowledge_table="knowledge_contents"
# )

# Knowledge base using Agno DB
study_knowledge = Knowledge(
    name="Study Planner Knowledge Base",
    vector_db=LanceDb(uri="tmp/study_lancedb", table_name="study_materials"),
    contents_db=agno_db
)

# Java microservice configuration
JAVA_SERVICE_URL = "http://localhost:8082/api/memory"