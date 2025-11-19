import requests
from datetime import datetime
from typing import List, Dict, Any
from config.config import JAVA_SERVICE_URL

def store_memory_java(session_state: Dict[str, Any], user_id: str, content: str) -> str:
    """Store content in Java memory service.
    
    Args:
        session_state: Current session state dictionary
        user_id: User identifier
        content: Content to store
        
    Returns:
        Status message about storage operation
    """
    try:
        response = requests.post(
            f"{JAVA_SERVICE_URL}/store",
            params={"userId": user_id},
            json=content,
            headers={"Content-Type": "application/json"},
            timeout=30
        )
        
        if response.status_code == 200:
            memory_record = response.json()
            
            if "java_memories" not in session_state:
                session_state["java_memories"] = []
            session_state["java_memories"].append(memory_record)
            
            return f"✅ Stored in Java service (ID: {memory_record.get('id', 'unknown')}) and cached locally"
        else:
            return f"❌ Java service error: {response.status_code} - {response.text}"
            
    except Exception as e:
        return f"❌ Java service connection failed: {str(e)}"

def retrieve_memories_java(session_state: Dict[str, Any], user_id: str) -> str:
    """Retrieve memories from Java service.
    
    Args:
        session_state: Current session state dictionary
        user_id: User identifier
        
    Returns:
        Retrieved memories summary
    """
    try:
        response = requests.get(f"{JAVA_SERVICE_URL}/retrieve/{user_id}", timeout=30)
        
        if response.status_code == 200:
            memories = response.json()
            session_state["java_memories"] = memories
            
            if not memories:
                return f"No memories found in Java service for user {user_id}"
            
            summary = [f"• {mem.get('content', 'No content')}" for mem in memories[:5]]
            return f"📋 Retrieved {len(memories)} memories from Java service:\n" + "\n".join(summary)
        else:
            return f"❌ Failed to retrieve from Java service: {response.status_code}"
            
    except Exception as e:
        return f"❌ Java service retrieval failed: {str(e)}"

def check_java_service_health() -> str:
    """Check Java memory service health.
    
    Returns:
        Health status message
    """
    try:
        health_url = JAVA_SERVICE_URL
        response = requests.get(health_url, timeout=10)
        return f"🟢 Java Memory Service: {response.text}" if response.status_code == 200 else f"🔴 Service unhealthy: {response.status_code}"
    except Exception as e:
        return f"🔴 Java service unreachable: {str(e)}"

GLOBAL_STATE = {
    "study_sessions": [],
    "java_memories": []
}

def store_study_session_hybrid(
    user_id: str,
    subject: str,
    duration: int,
    notes: str
) -> str:
    session_data = {
        "user_id": user_id,
        "subject": subject,
        "duration": duration,
        "notes": notes,
        "timestamp": datetime.now().isoformat()
    }
    GLOBAL_STATE["study_sessions"].append(session_data)
    try:
        response = requests.post(
            f"{JAVA_SERVICE_URL}/store",
            params={"userId": user_id},
            json=session_data,
            timeout=10
        )
        if response.status_code == 200:
            return f"Stored in both Agno and Java: {subject} ({duration} min)"
        else:
            return f"Stored in Agno only (Java error {response.status_code})"
    except Exception as e:
        return f"Stored in Agno only (Java unavailable): {e}"



def get_comprehensive_progress(session_state: Dict[str, Any], user_id: str) -> str:
    """Get comprehensive study progress from all sources.
    
    Args:
        session_state: Current session state dictionary
        user_id: User identifier
        
    Returns:
        Comprehensive progress report
    """
    agno_sessions = session_state.get("study_sessions", [])
    agno_total = sum(s.get("duration", 0) for s in agno_sessions)
    java_memories = session_state.get("java_memories", [])
    
    progress_report = f"""
📊 **COMPREHENSIVE STUDY PROGRESS**
🔹 Agno Sessions: {len(agno_sessions)} sessions, {agno_total} minutes total
🔹 Java Memories: {len(java_memories)} stored memories
🔹 Recent Subjects: {', '.join(set(s.get('subject', 'Unknown') for s in agno_sessions[-3:]))}
"""
    return progress_report