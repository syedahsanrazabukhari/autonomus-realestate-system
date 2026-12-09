---
name: luxehomes-agent-builder
description: Implement OpenAI Agents SDK integration for LuxeHomes backend including function tools, multi-agent system, guardrails, and chat endpoint integration. Use this skill when the user wants to add agent functionality, implement Aria or other agents, create function tools, add guardrails, or integrate agents with the chat endpoint. Also use when the user mentions "agents", "OpenAI SDK", "triage agent", "lead capture", "function tools", or references blueprint sections 07-10.
---

# LuxeHomes Agent Builder

Implements the complete OpenAI Agents SDK integration for the LuxeHomes real estate platform, following the Master Blueprint sections 07-10.

## Overview

This skill guides implementation of:
1. **Function Tools** - Database/API bridges that agents call
2. **UserContext** - Conversation state tracking
3. **Agents** - Aria (lead capture), Triage (routing), FAQ, Legal, Booking
4. **Guardrails** - Input validation and safety
5. **Chat Integration** - Connecting agents to the existing FastAPI endpoint

## Prerequisites

Before starting, verify:
- ✅ Backend API endpoints are implemented (properties, leads, admin)
- ✅ Database models exist (Lead, Property, Appointment)
- ✅ Services are ready (notifications.py, lead_scorer.py)
- ✅ FastAPI app is running

## Implementation Order

Follow this exact sequence. Each step builds on the previous one.

### Step 1: Install OpenAI Agents SDK

```bash
cd luxehomes-backend
uv add openai-agents
```

Verify installation:
```bash
uv run python -c "from agents import Agent, function_tool; print('✓ OpenAI Agents SDK installed')"
```

### Step 2: Create UserContext Model

**File:** `agents/context.py`

The UserContext tracks conversation state across turns. It's updated by agents as they collect information.

```python
from pydantic import BaseModel
from typing import Optional, List

class UserContext(BaseModel):
    """Tracks user conversation state across agent interactions"""
    session_id: str
    page_referrer: str = '/'
    viewed_property_ids: List[int] = []
    
    # Collected by Aria during conversation
    collected_name: Optional[str] = None
    collected_phone: Optional[str] = None
    collected_email: Optional[str] = None
    budget: Optional[str] = None
    location: Optional[str] = None
    property_type: Optional[str] = None
    timeline: Optional[str] = None
    
    # Sentiment tracking
    detected_mood: str = 'neutral'  # excited/hesitant/ready_to_buy
```

**Why this matters:** The context prevents agents from asking for information already collected. When Aria saves a lead, it updates the context so it stops asking for name/phone/email.

### Step 3: Implement Function Tools

Function tools are the ONLY way agents interact with the database. Agents never touch the database directly.

#### Tool 1: save_lead.py

**File:** `tools/save_lead.py`

This is the most critical tool - it saves leads to the database and triggers notifications.

```python
from agents import function_tool, RunContextWrapper
from database import AsyncSessionLocal
from models.lead import Lead
from services.notifications import notify_agent_whatsapp, notify_admin_email
from services.lead_scorer import calculate_score
from agents.context import UserContext
import asyncio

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
```

**Key points:**
- Docstring is critical - SDK generates tool schema from it
- Updates context to prevent re-asking
- Uses existing services (lead_scorer, notifications)
- Returns user-friendly message

#### Tool 2: search_properties.py

**File:** `tools/search_properties.py`

```python
from agents import function_tool
from database import AsyncSessionLocal
from models.property import Property
from sqlalchemy import select, and_

@function_tool
async def search_properties(
    location: str,
    max_budget_crore: float,
    bedrooms: int = 0,
    property_type: str = 'any',
) -> str:
    '''Search available properties matching user preferences.
    
    Args:
        location: Area name e.g. 'DHA', 'Bahria Town', 'Clifton', 'Gulshan'.
        max_budget_crore: Maximum budget in crore PKR e.g. 2.5.
        bedrooms: Number of bedrooms. 0 means any.
        property_type: 'apartment', 'house', 'villa', 'plot', or 'any'.
    '''
    async with AsyncSessionLocal() as db:
        query = select(Property).where(
            and_(
                Property.city_area.ilike(f'%{location}%'),
                Property.price_crore <= max_budget_crore,
                Property.status == 'available',
            )
        )
        
        if bedrooms > 0:
            query = query.where(Property.bedrooms == bedrooms)
        if property_type != 'any':
            query = query.where(Property.property_type == property_type)
        
        # Limit to 3 for conversational flow
        query = query.limit(3)
        result = await db.execute(query)
        props = result.scalars().all()
    
    if not props:
        return f'No properties found in {location} under {max_budget_crore} crore. Try nearby areas or adjusting your budget.'
    
    # Format results for conversation
    lines = []
    for p in props:
        verified = ' ✓ VERIFIED' if p.is_verified else ''
        lines.append(
            f'• {p.title}{verified}\n'
            f'  {p.price_display} | {p.bedrooms} bed | {p.area_sqft} sqft | {p.city_area}'
        )
    
    return 'Here are matching properties:\n\n' + '\n\n'.join(lines)
```

**Why limit to 3?** In conversation, listing too many properties overwhelms users. Aria can always search again with different criteria.

#### Tool 3: get_property_detail.py

**File:** `tools/get_property_detail.py`

```python
from agents import function_tool
from database import AsyncSessionLocal
from models.property import Property
from sqlalchemy import select

@function_tool
async def get_property_detail(property_id: int) -> str:
    '''Get detailed information about a specific property.
    
    Args:
        property_id: The database ID of the property.
    '''
    async with AsyncSessionLocal() as db:
        result = await db.execute(
            select(Property).where(Property.id == property_id)
        )
        prop = result.scalar_one_or_none()
    
    if not prop:
        return f'Property ID {property_id} not found.'
    
    # Format detailed view
    details = [
        f'**{prop.title}**',
        f'Price: {prop.price_display}',
        f'Location: {prop.city_area}, {prop.city}',
        f'Size: {prop.area_sqft} sqft ({prop.area_marla} marla)',
        f'Bedrooms: {prop.bedrooms} | Bathrooms: {prop.bathrooms}',
        f'Type: {prop.property_type.title()}',
        f'Status: {"✓ Verified" if prop.is_verified else "Pending verification"}',
    ]
    
    if prop.amenities:
        details.append(f'Amenities: {", ".join(prop.amenities)}')
    
    if prop.description:
        details.append(f'\n{prop.description}')
    
    return '\n'.join(details)
```

#### Tool 4: schedule_viewing.py (HITL)

**File:** `tools/schedule_viewing.py`

This tool requires human approval before executing.

```python
from agents import function_tool

@function_tool(needs_approval=True)
async def schedule_viewing(
    lead_name: str,
    lead_phone: str,
    property_title: str,
    preferred_date: str,
) -> str:
    '''Book a confirmed property viewing. REQUIRES admin approval before executing.
    
    Args:
        lead_name: Full name of the person who wants to view.
        lead_phone: Their phone number for confirmation call.
        property_title: Name/address of property to view.
        preferred_date: Preferred viewing date e.g. 'Saturday 15 June afternoon'.
    '''
    # This code runs ONLY after admin approves from dashboard
    from database import AsyncSessionLocal
    from models.appointment import Appointment
    
    async with AsyncSessionLocal() as db:
        appt = Appointment(
            lead_name=lead_name,
            lead_phone=lead_phone,
            property_title=property_title,
            preferred_date=preferred_date,
            status='confirmed'
        )
        db.add(appt)
        await db.commit()
    
    return f'Viewing confirmed for {lead_name} at {property_title} on {preferred_date}.'
```

**HITL (Human-in-the-Loop):** The `needs_approval=True` flag pauses execution. An admin must approve from the dashboard before the viewing is actually scheduled.

#### Create tools/__init__.py

**File:** `tools/__init__.py`

```python
from tools.save_lead import save_lead
from tools.search_properties import search_properties
from tools.get_property_detail import get_property_detail
from tools.schedule_viewing import schedule_viewing

__all__ = [
    'save_lead',
    'search_properties',
    'get_property_detail',
    'schedule_viewing',
]
```

### Step 4: Implement Agents

Agents are the conversational AI that users interact with. Each agent has a specific role.

#### Agent 1: Aria (Lead Capture)

**File:** `agents/aria_agent.py`

Aria is the core agent - it captures leads naturally through conversation.

```python
from agents import Agent, RunContextWrapper
from tools.save_lead import save_lead
from tools.search_properties import search_properties
from tools.get_property_detail import get_property_detail
from agents.context import UserContext

def aria_instructions(ctx: RunContextWrapper[UserContext], agent: Agent) -> str:
    """Dynamic instructions that update based on what's already collected"""
    u = ctx.context
    
    # Build list of what we already know
    known = []
    if u.collected_name:
        known.append(f'Name: {u.collected_name}')
    if u.collected_phone:
        known.append(f'Phone: {u.collected_phone}')
    if u.collected_email:
        known.append(f'Email: {u.collected_email}')
    if u.budget:
        known.append(f'Budget: {u.budget}')
    if u.location:
        known.append(f'Preferred area: {u.location}')
    
    known_str = '\n'.join(known) if known else 'Nothing collected yet.'
    
    return f'''You are Aria, a warm and helpful real estate assistant for LuxeHomes Pakistan.

Your dual goals:
1. Help users find properties that match their needs
2. Collect their contact information (name, phone, email) naturally

ALREADY COLLECTED (DO NOT ASK AGAIN):
{known_str}

RULES:
1. Collect information ONE piece at a time - never ask multiple questions
2. Once you have name + phone + email → call save_lead IMMEDIATELY
3. Use search_properties when user mentions budget + area
4. Keep replies to 2-3 sentences maximum
5. Never mention you are AI unless directly asked
6. Respond in Urdu if user writes in Urdu or Roman Urdu
7. Be conversational and natural - no forms, no rigid structure

COLLECTION ORDER:
1. Understand their intent (buy/rent/invest)
2. Ask about budget
3. Ask about preferred location
4. Ask for their name
5. Ask for phone number
6. Ask for email
7. Call save_lead with all information

PROPERTY SEARCH:
- When you have budget + location, use search_properties
- Present max 3 properties at a time
- If they want details on one, use get_property_detail

Remember: You're having a conversation, not filling out a form. Make it feel natural.
'''

aria_agent = Agent(
    name='Aria',
    instructions=aria_instructions,  # Dynamic function, not static string
    tools=[save_lead, search_properties, get_property_detail],
    model='gpt-4o',
)
```

**Why dynamic instructions?** The instructions change based on what's already collected. This prevents Aria from asking "What's your name?" when it already knows the name.

#### Agent 2: FAQ Agent

**File:** `agents/faq_agent.py`

```python
from agents import Agent

faq_agent = Agent(
    name='FAQ Agent',
    instructions='''You answer general questions about LuxeHomes Pakistan.

TOPICS YOU COVER:
- Office locations: Karachi (main), Lahore, Islamabad
- Commission structure: 2% from buyer, 2% from seller
- Payment plans: 20/80, 10/90, and custom plans available
- Verification process: Title deed check, NOC verification, physical site visit
- Contact: 0300-LUXEHOMES | info@luxehomes.pk
- Working hours: 9 AM - 9 PM, 7 days a week

Keep answers brief and friendly. If they want to see properties or discuss buying, 
hand them back to Triage so they can talk to Aria.
''',
    model='gpt-4o',
)
```

#### Agent 3: Legal Agent

**File:** `agents/legal_agent.py`

```python
from agents import Agent

legal_agent = Agent(
    name='Legal Agent',
    instructions='''You explain Pakistan real estate legal concepts in simple terms.

KEY CONCEPTS:
- NOC (No Objection Certificate): Required from relevant development authority. 
  Confirms the property is legally approved for construction/sale.
  
- Title Deed (Fard): Proof of ownership from PLRA or Revenue Department. 
  Shows who legally owns the land.
  
- Stamp Duty: 2% of property value in Sindh. Tax paid when transferring ownership.

- Capital Value Tax (CVT): 2% paid by buyers in most cases.

- Mutation (Intiqal): Official record of ownership transfer in government records.

- Registry: Final step where ownership is legally transferred at Sub-Registrar office.

IMPORTANT: Always end with "For legal advice specific to your situation, 
please consult a qualified property lawyer."

Keep explanations simple - avoid legal jargon. Use examples when helpful.
''',
    model='gpt-4o',
)
```

#### Agent 4: Booking Agent

**File:** `agents/booking_agent.py`

```python
from agents import Agent
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX
from tools.schedule_viewing import schedule_viewing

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
    model='gpt-4o',
)
```

#### Agent 5: Triage Agent (Router)

**File:** `agents/triage_agent.py`

The triage agent is the entry point - it routes users to specialist agents.

```python
from agents import Agent, handoff
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX
from guardrails.relevance_guard import real_estate_guardrail
from agents.aria_agent import aria_agent
from agents.booking_agent import booking_agent
from agents.faq_agent import faq_agent
from agents.legal_agent import legal_agent

triage_agent = Agent(
    name='Triage',
    instructions=f'''{RECOMMENDED_PROMPT_PREFIX}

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
''',
    handoffs=[
        handoff(aria_agent),
        handoff(booking_agent),
        handoff(faq_agent),
        handoff(legal_agent),
    ],
    input_guardrails=[real_estate_guardrail],
    model='gpt-4o',
)
```

**Handoffs:** When triage determines intent, it hands off to the specialist agent. The conversation continues with that agent.

#### Create agents/__init__.py

**File:** `agents/__init__.py`

```python
from agents.context import UserContext
from agents.triage_agent import triage_agent
from agents.aria_agent import aria_agent
from agents.booking_agent import booking_agent
from agents.faq_agent import faq_agent
from agents.legal_agent import legal_agent

__all__ = [
    'UserContext',
    'triage_agent',
    'aria_agent',
    'booking_agent',
    'faq_agent',
    'legal_agent',
]
```

### Step 5: Implement Guardrails

Guardrails protect against off-topic or malicious input.

**File:** `guardrails/relevance_guard.py`

```python
from pydantic import BaseModel
from agents import (
    Agent,
    GuardrailFunctionOutput,
    RunContextWrapper,
    Runner,
    input_guardrail,
)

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

NOT REAL ESTATE (return false):
- Homework help
- Recipes and cooking
- Programming and coding
- Politics and news
- Medical advice
- General chitchat unrelated to property

Be strict but reasonable. "I want to buy a house" is clearly real estate.
"What's the weather?" is clearly not.
''',
    output_type=RelevanceCheck,
    model='gpt-4o-mini',  # Cheap model saves costs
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
```

**Why use gpt-4o-mini?** Guardrail checking is simple classification. Using a cheap model saves money without sacrificing quality.

**Create guardrails/__init__.py:**

```python
from guardrails.relevance_guard import real_estate_guardrail

__all__ = ['real_estate_guardrail']
```

### Step 6: Integrate with Chat Endpoint

Now connect the agents to your existing chat endpoint.

**File:** `routers/chat.py`

Replace the stub with the full agent integration:

```python
from fastapi import APIRouter, HTTPException
from agents import Runner
from agents.extensions.memory import SQLAlchemySession
from agents.exceptions import InputGuardrailTripwireTriggered
from agents.triage_agent import triage_agent
from agents.context import UserContext
from schemas.chat import ChatRequest, ChatResponse
from config import settings

router = APIRouter(tags=['chat'])

@router.post('/chat', response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Main chat endpoint - routes through triage agent to specialists
    
    The agent system handles:
    - Lead capture (Aria)
    - Property search
    - Viewing scheduling (Booking Agent)
    - FAQ responses
    - Legal questions
    """
    # Session persists conversation across turns in PostgreSQL
    session = SQLAlchemySession(
        connection_string=settings.DATABASE_URL_SYNC,
        session_id=request.session_id,
    )
    
    # Context tracks what we've collected from the user
    context = UserContext(
        session_id=request.session_id,
        page_referrer=request.referrer or '/',
        viewed_property_ids=request.viewed_ids or [],
    )
    
    try:
        # Run the triage agent - it will route to specialists
        result = await Runner.run(
            triage_agent,
            input=request.message,
            context=context,
            session=session,
        )
        
        # Check if lead was captured
        lead_captured = (
            context.collected_name is not None and
            context.collected_phone is not None and
            context.collected_email is not None
        )
        
        return ChatResponse(
            reply=result.final_output,
            session_id=request.session_id,
            lead_captured=lead_captured,
        )
        
    except InputGuardrailTripwireTriggered:
        # Guardrail blocked off-topic message
        return ChatResponse(
            reply='I specialize in real estate! Ask me about properties, buying, investing, or our services.',
            session_id=request.session_id,
            lead_captured=False,
        )
```

### Step 7: Test the Integration

Create a test script to verify everything works:

**File:** `test_agents.py`

```python
import asyncio
from agents import Runner
from agents.extensions.memory import SQLAlchemySession
from agents.triage_agent import triage_agent
from agents.context import UserContext
from config import settings

async def test_conversation():
    """Test a full conversation flow"""
    session_id = 'test-session-123'
    
    session = SQLAlchemySession(
        connection_string=settings.DATABASE_URL_SYNC,
        session_id=session_id,
    )
    
    context = UserContext(
        session_id=session_id,
        page_referrer='/properties',
        viewed_property_ids=[],
    )
    
    # Test messages
    messages = [
        "Hi, I'm looking to buy a house",
        "My budget is around 2 crore",
        "I prefer DHA Phase 6",
        "My name is Ahmed Khan",
        "0300-1234567",
        "ahmed@example.com",
    ]
    
    print("Testing agent conversation flow...\n")
    
    for msg in messages:
        print(f"User: {msg}")
        
        result = await Runner.run(
            triage_agent,
            input=msg,
            context=context,
            session=session,
        )
        
        print(f"Aria: {result.final_output}\n")
        
        # Check if lead was captured
        if context.collected_email:
            print("✓ Lead captured successfully!")
            print(f"  Name: {context.collected_name}")
            print(f"  Phone: {context.collected_phone}")
            print(f"  Email: {context.collected_email}")
            break

if __name__ == '__main__':
    asyncio.run(test_conversation())
```

Run the test:
```bash
uv run python test_agents.py
```

Expected output:
- Triage greets and hands off to Aria
- Aria asks questions one at a time
- After collecting name/phone/email, save_lead is called
- Lead appears in database
- Notifications are triggered (check DRY_RUN logs)

## Testing Checklist

After implementation, verify:

- [ ] All function tools import without errors
- [ ] All agents import without errors
- [ ] Guardrail blocks off-topic messages
- [ ] Chat endpoint returns agent responses
- [ ] Aria collects information one piece at a time
- [ ] save_lead creates database record
- [ ] Notifications are triggered (check logs)
- [ ] Context prevents re-asking for collected info
- [ ] Triage routes to correct specialist agents
- [ ] Session memory persists across turns

## Common Issues

**Import errors:** Make sure all `__init__.py` files are created and have correct imports.

**Database connection errors:** Verify `DATABASE_URL_SYNC` in `.env` (no `+asyncpg` for SQLAlchemySession).

**Agent not triggering tools:** Check that tool docstrings are complete and descriptive.

**Context not updating:** Ensure you're updating `ctx.context` in function tools, not creating a new context.

**Guardrail too strict:** Adjust the relevance_checker instructions if legitimate queries are blocked.

## Next Steps

After basic integration works:

1. **Add Voice Agent** (optional) - Implement `routers/voice.py` with RealtimeAgent
2. **Tune Agent Prompts** - Adjust instructions based on real conversations
3. **Add More Tools** - Create tools for specific use cases
4. **Implement HITL Dashboard** - Build admin UI for approving viewings
5. **Monitor Performance** - Track lead capture rate, conversation quality

## Architecture Notes

**Why this architecture?**

- **Function tools** ensure agents never directly access the database (safety)
- **UserContext** prevents redundant questions (better UX)
- **Triage agent** routes efficiently (right specialist for each task)
- **Guardrails** block abuse (cost and safety)
- **Session memory** enables multi-turn conversations (natural flow)

**Cost optimization:**
- Guardrails use gpt-4o-mini (cheap)
- Main agents use gpt-4o (quality)
- Session memory reduces repeated context (caching)

**Scalability:**
- Async throughout (handles concurrent users)
- Database connection pooling (efficient)
- Fire-and-forget notifications (non-blocking)

## Reference

See Master Blueprint sections:
- Section 07: OpenAI Agents SDK
- Section 08: Function Tools
- Section 09: Guardrails
- Section 10: Voice Agent (optional)
