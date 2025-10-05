
# # tools/hybrid_tools.py
# import requests
# from datetime import datetime
# from typing import List, Dict, Any, Optional
# import os
# from agno.tools import tool

# # Load Java service URL from environment
# JAVA_SERVICE_URL: str = os.getenv("JAVA_SERVICE_URL", "http://localhost:8082")

# # -------------------------------
# # Java Microservice Tools
# # -------------------------------

# @tool
# def store_memory_java(
#     session_state: Dict[str, Any],
#     user_id: str,
#     content: str
# ) -> str:
#     """Store content in Java memory service AND session state."""
#     try:
#         response = requests.post(
#             f"{JAVA_SERVICE_URL}/store",
#             params={"userId": user_id},
#             json=content,
#             headers={"Content-Type": "application/json"},
#             timeout=30
#         )
#         if response.status_code == 200:
#             memory_record = response.json()
#             if "java_memories" not in session_state:
#                 session_state["java_memories"] = []
#             session_state["java_memories"].append(memory_record)
#             return f"✅ Stored in Java service (ID: {memory_record.get('id')}) and cached locally"
#         return f"❌ Java service error: {response.status_code} - {response.text}"
#     except Exception as e:
#         return f"❌ Java service connection failed: {str(e)}"


# def retrieve_memories_java(
#     session_state: Dict[str, Any],
#     user_id: str
# ) -> str:
#     """Retrieve memories from Java service and update session state."""
#     try:
#         response = requests.get(f"{JAVA_SERVICE_URL}/retrieve/{user_id}", timeout=30)
#         if response.status_code == 200:
#             memories = response.json()
#             session_state["java_memories"] = memories
#             if not memories:
#                 return f"No memories found in Java service for user {user_id}"
#             summary = [f"• {mem.get('content', 'No content')}" for mem in memories[:5]]
#             return f"📋 Retrieved {len(memories)} memories from Java service:\n" + "\n".join(summary)
#         return f"❌ Failed to retrieve from Java service: {response.status_code}"
#     except Exception as e:
#         return f"❌ Java service retrieval failed: {str(e)}"


# def check_java_service_health() -> str:
#     """Check Java memory service health."""
#     try:
#         response = requests.get(f"{JAVA_SERVICE_URL}/health", timeout=10)
#         return f"🟢 Java Memory Service: {response.text}" if response.status_code == 200 else f"🔴 Service unhealthy: {response.status_code}"
#     except Exception as e:
#         return f"🔴 Java service unreachable: {str(e)}"


# # -------------------------------
# # Agno DB + Session State Tools
# # -------------------------------

# def store_study_session_hybrid(
#     session_state: Dict[str, Any],
#     user_id: str,
#     subject: str,
#     duration: int,
#     notes: str
# ) -> str:
#     """Store study session in both session state and optionally Java service."""
#     session_data: Dict[str, Any] = {
#         "user_id": user_id,
#         "subject": subject,
#         "duration": duration,
#         "notes": notes,
#         "timestamp": datetime.now().isoformat(),
#         "source": "agno_session"
#     }

#     # Store in session state
#     if "study_sessions" not in session_state:
#         session_state["study_sessions"] = []
#     session_state["study_sessions"].append(session_data)

#     # Try to store in Java service
#     try:
#         java_content = f"Study Session - {subject}: {duration} minutes. Notes: {notes}"
#         requests.post(
#             f"{JAVA_SERVICE_URL}/store",
#             params={"userId": user_id},
#             json=java_content,
#             timeout=10
#         )
#         return f"📚 Study session stored in both Agno session and Java service: {subject} ({duration} min)"
#     except Exception:
#         return f"📚 Study session stored in Agno session (Java service unavailable): {subject} ({duration} min)"


# def get_comprehensive_progress(
#     session_state: Dict[str, Any],
#     user_id: str
# ) -> str:
#     """Get study progress from both Agno session state and Java service."""
#     # Agno sessions
#     agno_sessions: List[Dict[str, Any]] = session_state.get("study_sessions", [])
#     agno_total: int = sum(s.get("duration", 0) for s in agno_sessions)

#     # Java memories
#     java_memories: List[Dict[str, Any]] = session_state.get("java_memories", [])

#     recent_subjects = [s.get("subject", "Unknown") for s in agno_sessions[-3:]]
#     recent_subjects_str = ", ".join(set(recent_subjects)) if recent_subjects else "None"

#     progress_report = f"""
# 📊 **COMPREHENSIVE STUDY PROGRESS**
# 🔹 Agno Sessions: {len(agno_sessions)} sessions, {agno_total} minutes total
# 🔹 Java Memories: {len(java_memories)} stored memories
# 🔹 Recent Subjects: {recent_subjects_str}
# """
#     return progress_report


# tools/hybrid_tools.py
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

# def store_study_session_hybrid(session_state: Dict[str, Any], user_id: str, subject: str, duration: int, notes: str) -> str:
#     """Store study session in both session state and Java service.
    
#     Args:
#         session_state: Current session state dictionary
#         user_id: User identifier
#         subject: Study subject
#         duration: Duration in minutes
#         notes: Session notes
        
#     Returns:
#         Storage status message
#     """
#     session_data = {
#         "user_id": user_id,
#         "subject": subject,
#         "duration": duration,
#         "notes": notes,
#         "timestamp": datetime.now().isoformat(),
#         "source": "agno_session"
#     }
    
#     # Store in session state
#     if "study_sessions" not in session_state:
#         session_state["study_sessions"] = []
#     session_state["study_sessions"].append(session_data)
    
#     # Store in Java service
#     try:
#         java_content = f"Study Session - {subject}: {duration} minutes. Notes: {notes}"
#         requests.post(
#             f"{JAVA_SERVICE_URL}/store",
#             params={"userId": user_id},
#             json=java_content,
#             timeout=10
#         )
#         return f"📚 Study session stored in both systems: {subject} ({duration} min)"
#     except:
#         return f"📚 Study session stored in Agno session only: {subject} ({duration} min)"


# inside hybrid_tools.py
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