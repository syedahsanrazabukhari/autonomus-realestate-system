from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from schemas.chat import ChatRequest, ChatResponse
from agent_definitions.triage_agent import triage_agent
from agent_definitions.context import UserContext
from models.chat_session import ChatSession
from database import get_db
from agents import Runner
from agents.exceptions import InputGuardrailTripwireTriggered, OutputGuardrailTripwireTriggered
from config import settings
import uuid
import logging
import asyncio

logger = logging.getLogger(__name__)

# Configure logging format
logging.basicConfig(
    level=logging.INFO if settings.DEBUG else logging.WARNING,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

router = APIRouter(tags=['chat'])

@router.post('/chat', response_model=ChatResponse)
async def chat(request: ChatRequest, db: AsyncSession = Depends(get_db)):
    """
    Chat endpoint - Integrated with OpenAI Agents SDK

    Context is passed by reference and modified in-place by tools.
    We capture all modifications after the agent run completes.
    """

    # Load existing session or create new one
    result = await db.execute(
        select(ChatSession).where(ChatSession.session_id == request.session_id)
    )
    session_record = result.scalar_one_or_none()

    if not session_record:
        # Create new session
        session_record = ChatSession(
            session_id=request.session_id,
            context_data={}
        )
        db.add(session_record)
        await db.commit()
        await db.refresh(session_record)

    # Build UserContext from stored data + request
    context_data = session_record.context_data or {}

    # Create context object - this will be modified in-place by tools
    user_context = UserContext(
        session_id=request.session_id,
        page_referrer=request.referrer or context_data.get('page_referrer', '/'),
        viewed_property_ids=request.viewed_ids or context_data.get('viewed_property_ids', []),
        collected_name=context_data.get('collected_name'),
        collected_phone=context_data.get('collected_phone'),
        collected_email=context_data.get('collected_email'),
        budget=context_data.get('budget'),
        location=context_data.get('location'),
        property_type=context_data.get('property_type'),
        timeline=context_data.get('timeline'),
        detected_mood=context_data.get('detected_mood', 'neutral'),
    )

    if settings.DEBUG:
        logger.info(f"[Session {request.session_id}] User Message: {request.message}")
        logger.info(f"[Session {request.session_id}] Context BEFORE agent run: {user_context.__dict__}")

    # Run the agent with timeout protection
    try:
        logger.info(f"[Session {request.session_id}] Running triage_agent (Provider: {settings.API_PROVIDER}, Model: {settings.active_model})...")
        
        result = await asyncio.wait_for(
            Runner.run(
                triage_agent,
                input=request.message,
                context=user_context,
            ),
            timeout=45.0
        )

        # Extract response
        reply = result.final_output if isinstance(result.final_output, str) else str(result.final_output)
        
        if not reply or reply.strip() == "":
            logger.warning(f"[Session {request.session_id}] ⚠️ Agent returned an empty response!")
            reply = "I'm here to help, but I'm having trouble processing that right now. Could you please rephrase?"

        logger.info(f"[Session {request.session_id}] Agent Reply: {reply}")

        # Check if lead was captured
        lead_captured = bool(
            user_context.collected_name and
            user_context.collected_phone and
            user_context.collected_email
        )

        # Save updated context
        updated_context = {
            'page_referrer': user_context.page_referrer,
            'viewed_property_ids': user_context.viewed_property_ids,
            'collected_name': user_context.collected_name,
            'collected_phone': user_context.collected_phone,
            'collected_email': user_context.collected_email,
            'budget': user_context.budget,
            'location': user_context.location,
            'property_type': user_context.property_type,
            'timeline': user_context.timeline,
            'detected_mood': user_context.detected_mood,
        }

        if settings.DEBUG:
            logger.info(f"[Session {request.session_id}] Context AFTER agent run: {updated_context}")

        session_record.context_data = updated_context
        await db.commit()

        return ChatResponse(
            reply=reply,
            session_id=request.session_id,
            lead_captured=lead_captured
        )

    except asyncio.TimeoutError:
        # Agent took too long - save context and return friendly message
        logger.warning(f"[Session {request.session_id}] ⚠️ Agent timeout after 45s")

        # Save whatever context we have
        session_record.context_data = {
            'page_referrer': user_context.page_referrer,
            'viewed_property_ids': user_context.viewed_property_ids,
            'collected_name': user_context.collected_name,
            'collected_phone': user_context.collected_phone,
            'collected_email': user_context.collected_email,
            'budget': user_context.budget,
            'location': user_context.location,
            'property_type': user_context.property_type,
            'timeline': user_context.timeline,
            'detected_mood': user_context.detected_mood,
        }
        await db.commit()

        return ChatResponse(
            reply="I'm taking a bit longer than usual to process that. Could you please try again? I'm here to help!",
            session_id=request.session_id,
            lead_captured=False
        )

    except InputGuardrailTripwireTriggered:
        # Input guardrail blocked off-topic message
        # Still save context in case any info was collected before blocking
        session_record.context_data = {
            'page_referrer': user_context.page_referrer,
            'viewed_property_ids': user_context.viewed_property_ids,
            'collected_name': user_context.collected_name,
            'collected_phone': user_context.collected_phone,
            'collected_email': user_context.collected_email,
            'budget': user_context.budget,
            'location': user_context.location,
            'property_type': user_context.property_type,
            'timeline': user_context.timeline,
            'detected_mood': user_context.detected_mood,
        }
        await db.commit()
        return ChatResponse(
            reply='I specialize in real estate! Ask me about properties, buying, or investing in Pakistan.',
            session_id=request.session_id,
            lead_captured=False
        )

    except OutputGuardrailTripwireTriggered:
        # Output guardrail blocked sensitive data leak
        session_record.context_data = {
            'page_referrer': user_context.page_referrer,
            'viewed_property_ids': user_context.viewed_property_ids,
            'collected_name': user_context.collected_name,
            'collected_phone': user_context.collected_phone,
            'collected_email': user_context.collected_email,
            'budget': user_context.budget,
            'location': user_context.location,
            'property_type': user_context.property_type,
            'timeline': user_context.timeline,
            'detected_mood': user_context.detected_mood,
        }
        await db.commit()
        return ChatResponse(
            reply='I apologize, but I cannot share that information. How else can I help you with your property search?',
            session_id=request.session_id,
            lead_captured=False
        )

    except Exception as e:
        logger.error(f"Agent execution failed: {str(e)}", exc_info=True)
        await db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f'Agent execution failed: {str(e)}'
        )

@router.delete('/chat/session/{session_id}')
async def clear_chat_session(session_id: str, db: AsyncSession = Depends(get_db)):
    """Clear a chat session's context"""
    from sqlalchemy import delete
    await db.execute(delete(ChatSession).where(ChatSession.session_id == session_id))
    await db.commit()
    return {"status": "cleared"}
