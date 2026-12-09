from pydantic import BaseModel
from agents import (
    Agent,
    GuardrailFunctionOutput,
    RunContextWrapper,
    Runner,
    input_guardrail,
)
from config import settings

class RelevanceCheck(BaseModel):
    is_real_estate_related: bool
    reason: str

# Use cheap model for guardrail checking
relevance_checker = Agent(
    name='RelevanceChecker',
    instructions='''Check if the message relates to real estate topics:

REAL ESTATE TOPICS (return true):
- Property buying, selling, renting
- Real estate investment
- Property search and listings
- Home loans and financing
- Legal property questions (NOC, title deed, etc.)
- Agency services and commissions
- Property viewings and appointments
- Providing contact information (name, phone, email) - part of lead capture
- Budget and location information
- Property preferences and requirements
- Company information (offices, services, contact details)
- Questions about the real estate company

NOT REAL ESTATE (return false):
- Homework help
- Recipes and cooking
- Programming and coding
- Politics and news
- Medical advice
- General chitchat unrelated to property
- Weather (unless related to property viewing)

IMPORTANT:
- Messages providing personal information (name, phone, email) are real estate related
- Questions about the company (offices, services, team) are real estate related
- Be reasonable, not overly strict

Examples:
- "I want to buy a house" → TRUE (clearly real estate)
- "My name is Ahmed" → TRUE (providing contact info)
- "Where are your offices?" → TRUE (company information)
- "What's the weather?" → FALSE (not real estate)
- "Help me with my homework" → FALSE (not real estate)
''',
    output_type=RelevanceCheck,
    model=settings.active_model,  # Use configured model (OpenAI or Groq)
)

@input_guardrail
async def real_estate_guardrail(
    ctx: RunContextWrapper,
    agent: Agent,
    input: str
) -> GuardrailFunctionOutput:
    """Blocks off-topic messages before they reach the main agents"""
    result = await Runner.run(relevance_checker, input, context=ctx.context)

    return GuardrailFunctionOutput(
        output_info=result.final_output,
        tripwire_triggered=not result.final_output.is_real_estate_related,
    )
