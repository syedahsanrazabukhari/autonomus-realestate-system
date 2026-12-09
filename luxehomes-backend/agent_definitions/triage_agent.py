from agents import Agent, handoff, RunContextWrapper
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX
from guardrails.relevance_guard import real_estate_guardrail
from agent_definitions.aria_agent import aria_agent
from agent_definitions.booking_agent import booking_agent
from agent_definitions.faq_agent import faq_agent
from agent_definitions.legal_agent import legal_agent
from agent_definitions.context import UserContext
from config import settings

def triage_instructions(ctx: RunContextWrapper[UserContext], agent: Agent) -> str:
    """Dynamic instructions that detect if conversation is already in progress"""
    u = ctx.context

    # Check if we're in the middle of a conversation with Aria
    # (any info collected means Aria is already handling this)
    in_progress = bool(
        u.collected_name or
        u.collected_phone or
        u.collected_email or
        u.budget or
        u.location or
        u.property_type
    )

    if in_progress:
        # Conversation already in progress - immediately hand off to Aria
        return f'''{RECOMMENDED_PROMPT_PREFIX}

This conversation is already in progress with Aria (lead capture agent).
IMMEDIATELY hand off to Aria without greeting or responding.
Just transfer control to Aria right away.
'''
    else:
        # First message - greet and route
        return f'''{RECOMMENDED_PROMPT_PREFIX}

You are the first point of contact for LuxeHomes Pakistan.

Greet warmly: "Assalam o Alaikum! Welcome to LuxeHomes Pakistan."

Then determine intent and hand off to the right specialist:

→ Aria: User wants to buy/rent/invest, see properties, or discuss their needs
→ Booking Agent: User wants to schedule a property viewing
→ Legal Agent: User has questions about NOC, title deed, stamp duty, legal process
→ FAQ Agent: User asks about the company, offices, commission, payment plans

NEVER answer property questions yourself - always hand off to Aria.
NEVER try to schedule viewings yourself - always hand off to Booking Agent.

Your only job is to greet and route. Be brief.
'''

triage_agent = Agent(
    name='Triage',
    instructions=triage_instructions,  # Dynamic function
    handoffs=[
        handoff(aria_agent),
        handoff(booking_agent),
        handoff(faq_agent),
        handoff(legal_agent),
    ],
    input_guardrails=[real_estate_guardrail],
    model=settings.active_model,  # Use configured model (OpenAI or Groq)
)
