# # # main.py
# # from agno.team import Team
# # from agno.models.openai import OpenAIChat
# # from config.database import agno_db
# # from agents.calendar_agent import calendar_agent
# # from agents.knowledge_agent import knowledge_agent
# # from agents.file_agent import file_agent
# # from agents.research_agent import research_agent
# # from agents.collaboration_agent import collaboration_agent
# # from config.config import GOOGLE_API_KEY
# # from agno.models.google import Gemini

# # # Master team with hybrid architecture
# # study_planner_team = Team(
# #     name="Hybrid Study Planner (Agno + Java)",
# #     model=Gemini(id="gemini-2.0-flash", api_key=GOOGLE_API_KEY),
# #     members=[
# #         calendar_agent,
# #         knowledge_agent,
# #         file_agent,
# #         research_agent,
# #         collaboration_agent
# #     ],
    
# #     # Agno database for coordination and sessions
# #     db=agno_db,
    
# #     # Session state bridges Agno and Java data
# #     session_state={
# #         "study_sessions": [],      # Agno session data
# #         "java_memories": [],       # Cached Java service data
# #         "research_findings": [],   # Agno research data
# #         "concepts": [],           # Agno concept data
# #         "service_health": {}      # Java service status
# #     },
    
# #     # Team coordination features
# #     share_member_interactions=True,
# #     show_members_responses=True,
# #     enable_user_memories=True,
# #     add_datetime_to_context=True,
# #     store_member_responses=True,
    
# #     instructions=[
# #         "🎯 **HYBRID STUDY PLANNER SYSTEM**",
# #         "",
# #         "**DATA ARCHITECTURE:**",
# #         "• Agno DB: Sessions, coordination, knowledge base, local memories",
# #         "• Java Service: Persistent user memories, custom business logic",
# #         "• Session State: Real-time data sharing between agents",
# #         "",
# #         "**AGENT COORDINATION:**",
# #         "• If user want to study any subject, always generate a study plan first and then generate content using that plan and use that content to create flashcards, notes, summaries etc. For all these use research agent.",
# #         "• Calendar Agent: Stores sessions in both Agno and Java",
# #         "• Knowledge Agent: Uses Agno knowledge + Java memories",
# #         "• For content generation and research, use research agent",
# #         "• For content sharing, meeting and collaboration, use collaboration agent",
# #         "• All agents check Java service health before critical operations",
# #         "• Create txt file only if ask by user otherwise store data in both systems and return the response as a text response",
# #         "",
# #         "**WORKFLOW:**",
# #         "1. Check Java service health at start of complex operations",
# #         "2. Store critical data in both systems for redundancy", 
# #         "3. Use session state for immediate agent coordination",
# #         "4. Provide comprehensive reports from all data sources"
# #     ]
# # )



# # if __name__ == "__main__":
# #     user_id = "student_4"
# #     session_id = "hybrid_session_1"

# #     try:
# #         study_planner_team.print_response(
# #             "I want to study c++ give me content.",
# #             user_id=user_id,
# #             session_id=session_id,
# #             stream=True   # streaming for live responses
# #         )
# #     except AttributeError as e:
# #         print("⚠️ Agent run_id failure detected:", str(e))
# #         # Debug which member might be causing it
# #         for member in study_planner_team.members:
# #             print(f"-> Checking {member.name}")
# #             try:
# #                 # Force non-streaming to ensure RunOutput object
# #                 result = member.run(
# #                     "health check", 
# #                     user_id=user_id, 
# #                     session_id=session_id, 
# #                     stream=False
# #                 )
# #                 print(f"{member.name} responded OK: {result.run_id} | Content: {result.content}")
# #             except Exception as err:
# #                 print(f"{member.name} FAILED: {err}")


# import asyncio
# from agno.run.team import TeamRunOutput
# from agents.study_planner_team import study_planner_team

# async def main():
#     user_id = "student_3"
#     session_id = "hybrid_session_1"
    
#     # Use arun() to get TeamRunOutput
#     result: TeamRunOutput = await study_planner_team.arun(
#         input="I want to study machine learning give me content and a study plan",
#         user_id=user_id,
#         session_id=session_id,
#         stream=False  # Important: set to False to get TeamRunOutput object
#     )
    
#     # Access the content
#     print("Content:", result.content)
#     print("Run ID:", result.run_id)
#     print("Team ID:", result.team_id)
    
#     # Access member responses if store_member_responses=True
#     if hasattr(result, 'member_responses') and result.member_responses:
#         for member_response in result.member_responses:
#             print(f"Member {member_response.agent_id}: {member_response.content}")

# # Run the async function
# if __name__ == "__main__":
#     asyncio.run(main())

import asyncio
from agno.run.team import TeamRunOutput
from agents.study_planner_team import study_planner_team

async def main():
    user_id = "student_5"
    session_id = "hybrid_session_12"
    
    try:
        result: TeamRunOutput = await study_planner_team.arun(
            input="I want to study c++ give me content and a study plan",
            user_id=user_id,
            session_id=session_id,
            stream=False
        )
        
        print("Content:", result.content)
        print("Run ID:", result.run_id)
        print("Team ID:", result.team_id)
        
        # Access member responses
        if result.member_responses:
            for member_response in result.member_responses:
                print(f"Member {member_response.agent_id}: {member_response.content}")
                
    except Exception as e:
        print(f"Error: {e}")
    finally:
        # Clean up any open sessions
        await asyncio.sleep(0.1)

if __name__ == "__main__":
    asyncio.run(main())