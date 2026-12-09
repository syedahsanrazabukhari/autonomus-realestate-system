from agents import function_tool, RunContextWrapper
from database import AsyncSessionLocal
from models.lead import Lead
from services.notifications import notify_agent_whatsapp, notify_admin_email
from services.lead_scorer import calculate_score
from agent_definitions.context import UserContext
import asyncio
import logging

logger = logging.getLogger(__name__)

@function_tool
async def save_lead(
    ctx: RunContextWrapper[UserContext],
    name: str,
    phone: str,
    email: str,
    budget: str,
    location: str,
    property_type: str,
    timeline: str,
) -> str:
    '''Save a qualified lead after collecting name, phone, and email.

    Args:
        name: Full name of the prospect.
        phone: Pakistani phone number e.g. 0300-1234567.
        email: Email address.
        budget: Budget range e.g. '1.5-2 crore' or '50 lakh'.
        location: Preferred area e.g. 'DHA Phase 6 Karachi'.
        property_type: Type e.g. 'apartment', 'house', 'villa', 'plot'.
        timeline: When they want to buy e.g. 'immediate', '3 months', 'just exploring'.
    '''
    logger.info(f"💾 save_lead called!")
    logger.info(f"   Name: {name}")
    logger.info(f"   Phone: {phone}")
    logger.info(f"   Email: {email}")
    logger.info(f"   Budget: {budget}")
    logger.info(f"   Location: {location}")

    # Update context so Aria stops asking for this info
    ctx.context.collected_name = name
    ctx.context.collected_phone = phone
    ctx.context.collected_email = email
    ctx.context.budget = budget
    ctx.context.location = location
    ctx.context.property_type = property_type
    ctx.context.timeline = timeline

    # Calculate lead score
    score = calculate_score(budget, timeline, ctx.context.viewed_property_ids)
    logger.info(f"   Score: {score}/100")

    # Save to database
    async with AsyncSessionLocal() as db:
        lead = Lead(
            name=name,
            phone=phone,
            email=email,
            budget=budget,
            location=location,
            property_type=property_type,
            timeline=timeline,
            source='chatbot',
            score=score,
            session_id=ctx.context.session_id
        )
        db.add(lead)
        await db.commit()
        await db.refresh(lead)

    # Send notifications (fire and forget - don't block the response)
    asyncio.create_task(notify_agent_whatsapp(name, phone, budget, location, score))
    asyncio.create_task(notify_admin_email(lead))

    return f'Thank you {name}! Our agent will call you at {phone} within 24 hours.'
