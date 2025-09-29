# tools/hybrid_tools.py
import requests
from datetime import datetime
from typing import List, Dict
import os

JAVA_SERVICE_URL = os.getenv("JAVA_SERVICE_URL")
# Java microservice tools
def store_memory_java(session_state, user_id: str, content: str) -> str:
    """Store content in Java memory service AND session state."""
    try:
        # Store in Java microservice
        response = requests.post(
            f"{JAVA_SERVICE_URL}/store",
            params={"userId": user_id},
            json=content,
            headers={"Content-Type": "application/json"},
            timeout=30
        )
        
        if response.status_code == 200:
            memory_record = response.json()
            
            # Also cache in session_state for immediate team access
            if "java_memories" not in session_state:
                session_state["java_memories"] = []
            session_state["java_memories"].append(memory_record)
            
            return f"✅ Stored in Java service (ID: {memory_record.get('id')}) and cached locally"
        else:
            return f"❌ Java service error: {response.status_code} - {response.text}"
            
    except Exception as e:
        return f"❌ Java service connection failed: {str(e)}"

def retrieve_memories_java(session_state, user_id: str) -> str:
    """Retrieve memories from Java service and update session state."""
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
    """Check Java memory service health."""
    try:
        response = requests.get(f"{JAVA_SERVICE_URL}/health", timeout=10)
        return f"🟢 Java Memory Service: {response.text}" if response.status_code == 200 else f"🔴 Service unhealthy: {response.status_code}"
    except Exception as e:
        return f"🔴 Java service unreachable: {str(e)}"

# Agno DB + Session State tools
def store_study_session_hybrid(session_state, user_id: str, subject: str, duration: int, notes: str) -> str:
    """Store study session in both session state and optionally Java service."""
    session_data = {
        "user_id": user_id,
        "subject": subject,
        "duration": duration,
        "notes": notes,
        "timestamp": datetime.now().isoformat(),
        "source": "agno_session"
    }
    
    # Store in session state (immediate access)
    if "study_sessions" not in session_state:
        session_state["study_sessions"] = []
    session_state["study_sessions"].append(session_data)
    
    # Also store in Java service for persistence
    try:
        java_content = f"Study Session - {subject}: {duration} minutes. Notes: {notes}"
        requests.post(
            f"{JAVA_SERVICE_URL}/store",
            params={"userId": user_id},
            json=java_content,
            timeout=10
        )
        return f"📚 Study session stored in both Agno session and Java service: {subject} ({duration} min)"
    except:
        return f"📚 Study session stored in Agno session (Java service unavailable): {subject} ({duration} min)"

def get_comprehensive_progress(session_state, user_id: str) -> str:
    """Get study progress from both Agno session state and Java service."""
    # Get from session state
    agno_sessions = session_state.get("study_sessions", [])
    agno_total = sum(s.get("duration", 0) for s in agno_sessions)
    
    # Try to get from Java service
    java_memories = session_state.get("java_memories", [])
    
    progress_report = f"""
📊 **COMPREHENSIVE STUDY PROGRESS**
🔹 Agno Sessions: {len(agno_sessions)} sessions, {agno_total} minutes total
🔹 Java Memories: {len(java_memories)} stored memories
🔹 Recent Subjects: {', '.join(set(s.get('subject', 'Unknown') for s in agno_sessions[-3:]))}
"""
    return progress_report