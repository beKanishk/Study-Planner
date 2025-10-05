from typing import List
import requests
import os
from datetime import datetime

JAVA_URL = os.getenv("JAVA_SERVICE_URL", "http://localhost:8082/api/memory")

# A global in-memory cache (for session_state equivalent)
GLOBAL_STATE = {
    "collaboration_sessions": []
}

def store_collab(user_id: str, session_type: str, participants: List[str], summary: str) -> str:
    record = {
        "user_id": user_id,
        "session_type": session_type,
        "participants": participants,
        "summary": summary,
        "timestamp": datetime.now().isoformat(),
    }
    GLOBAL_STATE["collaboration_sessions"].append(record)
    try:
        resp = requests.post(
            f"{JAVA_URL}/store",
            params={"userId": user_id},
            json=summary,  # or structured content
            timeout=10
        )
        if resp.status_code == 200:
            return f"Stored collaboration in both systems: {session_type}"
        return f"Stored in local but Java error {resp.status_code}"
    except Exception as e:
        return f"Stored locally; Java unavailable: {e}"

def get_collab_history(user_id: str) -> str:
    sessions = GLOBAL_STATE["collaboration_sessions"]
    return f"Collaborations: {len(sessions)}"