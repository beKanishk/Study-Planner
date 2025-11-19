import asyncio
from agno.run.team import TeamRunOutput
from agents.study_planner_team import study_planner_team
from datetime import datetime, timedelta

async def main():
    user_id = "student_9"
    session_id = "hybrid_session_15"
    today = datetime.now().strftime("%Y-%m-%d")
    tomorrow = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")
    try:
        result: TeamRunOutput = await study_planner_team.arun(
            # input="I want to study machine learning. Create a study plan and schedule sessions.",
            input = f"""
                Please book a call with these details:
                - Start Time: 2025-11-08T09:30:00+05:30
                - Name: Agno Agent Test
                - Email: studioone.tech@gmail.com

                After booking, please verify the booking exists.
                If not able to book on this time book on any slot available.
                """,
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