import os
from fastapi import FastAPI
from pydantic import BaseModel
import httpx
from typing import List, Optional, Any

from agno.agent import Agent
from agno.models.google import Gemini
# from agno.db.sqlite import SqliteDb  # Optional if you want agent session storage

# ---------- Memory client for your Java memory API ----------
class MemoryClient:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")

    async def store(self, user_id: str, content: str):
        url = f"{self.base_url}/api/memory/store"
        params = {"userId": user_id}
        payload = {"content": content}  # Wrap content as JSON object expected by Spring Boot
        async with httpx.AsyncClient() as client:
            resp = await client.post(url, params=params, json=payload)
        resp.raise_for_status()
        return resp.json()

    async def retrieve(self, user_id: str) -> List[Any]:
        url = f"{self.base_url}/api/memory/retrieve/{user_id}"
        async with httpx.AsyncClient() as client:
            resp = await client.get(url)
        resp.raise_for_status()
        return resp.json()


# ---------- FastAPI wrapper for master agent ----------
app = FastAPI()

class QueryRequest(BaseModel):
    user_id: str
    query: str

class QueryResponse(BaseModel):
    response: str
    memory_added: Optional[str] = None

@app.post("/master/query", response_model=QueryResponse)
async def master_query(req: QueryRequest):
    mem_client = MemoryClient(base_url="http://localhost:8082")

    # 1. Load past memory (if any)
    past_memories = await mem_client.retrieve(req.user_id)  # list of dicts

    # 2. Build memory context string
    memory_context = ""
    for rec in past_memories:
        # Extract only the 'content' field
        memory_context += rec.get("content", "") + "\n"

    # 3. Initialize Gemini model
    gemini = Gemini(id="gemini-2.0-flash")

    # 4. Create Agent
    agent = Agent(
        model=gemini,
        description="Master agent using Gemini, with external memory injection",
        markdown=True,
        debug_mode=True
        # Optionally: db=SqliteDb(db_file="some.db")
    )

    # 5. Combine memory context and user query
    combined_input = memory_context + "\nUser: " + req.query

    # 6. Run the agent
    run_output = await agent.arun(combined_input)

    # Extract string text from RunOutput
    if hasattr(run_output, "output_text"):
        result = run_output.output_text
    else:
        result = str(run_output)

    # 7. Store memory
    await mem_client.store(req.user_id, f"User: {req.query}")
    await mem_client.store(req.user_id, f"Agent: {result}")

    return QueryResponse(response=result, memory_added=req.query)



if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
