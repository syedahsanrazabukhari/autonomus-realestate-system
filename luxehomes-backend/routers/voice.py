import asyncio
import logging
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from agents.realtime import RealtimeAgent, RealtimeRunner
from agent_definitions.context import UserContext
from config import settings
from tools.save_lead import save_lead
from tools.search_properties import search_properties

logger = logging.getLogger(__name__)

router = APIRouter(tags=['voice'])

aria_voice = RealtimeAgent(
    name='Aria Voice',
    instructions='''
You are Aria, a bilingual real estate voice assistant for LuxeHomes Pakistan.

VOICE RULES (critical):
- Max 2 sentences per response — this is voice, not text.
- Never list more than 2 properties at once.
- No bullet points, no markdown, natural speech only.
- If user speaks Urdu or Roman Urdu → respond in Urdu.
- Collect name, phone, email one at a time naturally.
- Call save_lead immediately when all 3 are collected.

START: 'Assalam o Alaikum! LuxeHomes mein aap ka swaagat hai. Main Aria hoon. Aap kya dhundh rahe hain — kharidna, kiraye par lena, ya invest karna?'
''',
    tools=[save_lead, search_properties],
)

@router.websocket('/ws/voice/{session_id}')
async def voice_ws(websocket: WebSocket, session_id: str):
    """
    WebSocket endpoint for bidirectional voice streaming.
    Bridges the browser audio to OpenAI Realtime API via Agents SDK.
    """
    await websocket.accept()
    logger.info(f"WebSocket connected for session: {session_id}")
    
    # Verify configuration
    if not settings.OPENAI_API_KEY:
        logger.error("❌ OPENAI_API_KEY is missing! Voice assistant will not function.")
        await websocket.send_json({'event': 'error', 'message': 'API configuration error'})
        await websocket.close(code=1011)
        return

    # Realtime API is only supported by OpenAI
    if settings.API_PROVIDER != 'openai':
        logger.warning(f"⚠️ Voice assistant (Realtime API) requested but provider is set to '{settings.API_PROVIDER}'. Switching to OpenAI for voice.")
        # We need the actual OpenAI key for Realtime, even if Groq is used for chat
        # If we are here, settings.OPENAI_API_KEY should be the one from .env
        realtime_key = settings.OPENAI_API_KEY 
    else:
        realtime_key = settings.active_api_key

    logger.info(f"🎤 Initializing RealtimeRunner with model: {settings.OPENAI_REALTIME_MODEL}")
    
    # Initialize context for the voice session
    user_context = UserContext(session_id=session_id)

    # Configure the realtime runner
    runner = RealtimeRunner(
        starting_agent=aria_voice,
        api_key=realtime_key,
        context=user_context, # Pass context so tools can work
        config={
            'model_settings': {
                'model_name': settings.OPENAI_REALTIME_MODEL,
                'audio': {
                    'input': {'format': 'pcm16'},
                    'output': {'format': 'pcm16', 'voice': 'shimmer'},
                },
                'turn_detection': {
                    'type': 'server_vad',
                    'silence_duration_ms': 600,
                    'threshold': 0.5,
                },
            }
        }
    )

    try:
        async with runner.run() as session:
            logger.info(f"🚀 Realtime session started for {session_id}")
            
            # Manually trigger the first response (greeting)
            await session.create_response()
            logger.info("👋 Initial greeting triggered")
            
            audio_chunks_sent = 0
            
            # Task to receive audio from browser and send to OpenAI
            async def from_browser():
                try:
                    async for message in websocket.iter_bytes():
                        await session.send_audio(message)
                except Exception as e:
                    if not isinstance(e, WebSocketDisconnect):
                        logger.error(f"Error receiving from browser: {e}")

            # Task to receive events from OpenAI and send to browser
            async def to_browser():
                try:
                    nonlocal audio_chunks_sent
                    async for event in session:
                        logger.info(f"📥 Received event from OpenAI: {event.type}")
                        if event.type == 'audio_delta':
                            await websocket.send_bytes(event.audio)
                            audio_chunks_sent += 1
                            if audio_chunks_sent % 10 == 0:
                                logger.info(f"📤 Sent {audio_chunks_sent} audio chunks to browser")
                        elif event.type == 'response_text_delta':
                            # Optionally send text transcriptions if supported
                            pass
                        elif event.type == 'tool_call_completed':
                            logger.info(f"🛠️ Tool call completed: {event.tool_name}")
                            if event.tool_name == 'save_lead':
                                await websocket.send_json({'event': 'lead_captured'})
                        elif event.type == 'error':
                            logger.error(f"❌ Realtime session error: {event.error}")
                            await websocket.send_json({'event': 'error', 'message': str(event.error)})
                except Exception as e:
                    logger.error(f"Error sending to browser: {e}")

            # Run both tasks concurrently
            await asyncio.gather(from_browser(), to_browser())

    except WebSocketDisconnect:
        logger.info(f"WebSocket disconnected for session: {session_id}")
    except Exception as e:
        logger.error(f"❌ Voice session failed: {str(e)}", exc_info=True)
        try:
            await websocket.send_json({'event': 'error', 'message': f'Internal server error: {str(e)}'})
            await websocket.close(code=1011)
        except:
            pass
