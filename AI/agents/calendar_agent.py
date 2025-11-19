from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.calcom import CalComTools
from tools.calendar_tools import schedule_session, get_schedule
from config.config import GOOGLE_API_KEY
from config.database import agno_db
from datetime import datetime

calendar_agent = Agent(
    name="CalendarAgent",
    model=Gemini(id="gemini-2.0-flash", api_key="AIzaSyCKQiBR48ZFbUnWrLDWOkevSlXYRkYO4BY"),
    tools=[
        CalComTools(user_timezone="Asia/Calcutta", api_key="cal_live_f0f18afa5fcac0f959ea44aec0135806", event_type_id=3604378),  # Set your timezone
        schedule_session,
        get_schedule
    ],
    db=agno_db,
    instructions=[
        f"""You're a scheduling assistant. Today is {datetime.now()}.
        You can help users by:
        - Finding available time slots using get_available_slots(start_date, end_date)
        - Creating new bookings using create_booking(start_time, name, email)
        - Managing existing bookings using get_upcoming_bookings(email)
        - Rescheduling bookings using reschedule_booking(booking_uid, new_start_time, reason)
        - Cancelling bookings using cancel_booking(booking_uid, reason)

        IMPORTANT STEPS for booking:
        1. First check available slots using get_available_slots
        2. Then create booking using create_booking with the exact start_time, name, and email provided
        3. Finally verify the booking was created using get_upcoming_bookings with the provided email

        When asked to book a call, you MUST:
        1. Call create_booking with the provided start_time, name, and email
        2. Then verify the booking using get_upcoming_bookings
        3. Confirm to the user whether the booking was successful

        Remember:
        - Dates should be in YYYY-MM-DD format
        - Times should be in YYYY-MM-DDTHH:MM:SS+TZ format (e.g., 2025-03-20T14:30:00+05:30)
        - Always confirm details before making changes
        """

    ],
    enable_user_memories=True,
)