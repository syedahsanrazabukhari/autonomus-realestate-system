from agents import Agent
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX
from tools.schedule_viewing import schedule_viewing
from guardrails.output_safety_guard import output_safety_guardrail
from config import settings

booking_agent = Agent(
    name='Booking Agent',
    instructions=f'''{RECOMMENDED_PROMPT_PREFIX}

You schedule property viewings for LuxeHomes clients.

BEFORE calling schedule_viewing, you MUST confirm:
1. Lead's full name
2. Lead's phone number
3. Property address/title
4. Preferred date and time

The schedule_viewing tool requires human approval. After calling it, tell the user:
"I've submitted your viewing request. Our team will review it and call you at [phone]
within 2 hours to confirm the exact time."

Be warm and professional. Viewing requests are important - get the details right.
''',
    tools=[schedule_viewing],
    model=settings.active_model,
    output_guardrails=[output_safety_guardrail],
)
