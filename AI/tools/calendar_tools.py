from typing import Optional
import requests
from datetime import datetime
import os

JAVA_URL = os.getenv("JAVA_SERVICE_URL", "http://localhost:8082/api/memory")

GLOBAL_CAL = []

def schedule_session(user_id: str, subject: str, duration_minutes: int, when: str) -> str:
    rec = {
        "user_id": user_id,
        "subject": subject,
        "duration": duration_minutes,
        "time": when,
        "timestamp": datetime.now().isoformat()
    }
    GLOBAL_CAL.append(rec)
    try:
        resp = requests.post(
            f"{JAVA_URL}/store",
            params={"userId": user_id},
            json=rec,
            timeout=10
        )
        if resp.status_code == 200:
            return f"Scheduled session {subject} for {duration_minutes} mins at {when}"
        else:
            return f"Scheduled locally; Java error {resp.status_code}"
    except Exception as e:
        return f"Scheduled locally; Java unavailable: {e}"

def get_schedule(user_id: str) -> str:
    items = [r for r in GLOBAL_CAL if r.get("user_id") == user_id]
    return f"You have {len(items)} sessions"