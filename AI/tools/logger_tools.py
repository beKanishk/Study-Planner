import requests
from typing import Dict, Any, Optional

LOGGER_SERVICE_URL = "http://localhost:8084/api/logs"

def log_event(
    level: str,
    source_system: str,
    source_agent: str,
    user_id: str,
    session_id: str,
    message: str,
    details: Optional[Dict[str, Any]] = None,
    error_stack: Optional[str] = None,
    correlation_id: Optional[str] = None,
) -> str:
    payload = {
        "level": level,
        "sourceSystem": source_system,
        "sourceAgent": source_agent,
        "userId": user_id,
        "sessionId": session_id,
        "message": message,
        "details": None if details is None else str(details),
        "errorStack": error_stack,
        "correlationId": correlation_id,
    }
    try:
        resp = requests.post(LOGGER_SERVICE_URL, json=payload, timeout=5)
        if resp.status_code == 200:
            return "✅ Logged to logger-service"
        return f"⚠️ Logger-service error: {resp.status_code} {resp.text}"
    except Exception as e:
        return f"❌ Logger-service unreachable: {e}"
