# CLAUDE CODE — MASTER IMPLEMENTATION BLUEPRINT
# LUXEHOMES PAKISTAN
## AI-Powered Real Estate Platform
**Autonomous Lead Generation · Voice AI · Multi-Agent System**

Version 1.0 · Full Implementation Spec · 2026

**Tech Stack:** Next.js 14 | FastAPI | Python 3.13 | uv
**Services:** OpenAI Agents SDK | gpt-realtime-1.5 | PostgreSQL | Tailwind CSS

> "Your properties sell 24/7 — even while you sleep."

---

## Table of Contents
01. [Project Overview & Goals](#01-project-overview--goals)
02. [Prerequisites & UV Setup](#02-prerequisites--uv-setup)
03. [Complete Folder Structure](#03-complete-folder-structure)
04. [Environment Variables](#04-environment-variables)
05. [Database Schema](#05-database-schema)
06. [Backend — FastAPI Implementation](#06-backend--fastapi-implementation)
07. [OpenAI Agents SDK — All Agents](#07-openai-agents-sdk--all-agents)
08. [Function Tools](#08-function-tools)
09. [Guardrails](#09-guardrails)
10. [Voice Agent (Realtime)](#10-voice-agent-realtime)
11. [Frontend — Next.js](#11-frontend--nextjs)
12. [Admin Dashboard](#12-admin-dashboard)
13. [Notifications](#13-notifications)
14. [Deployment](#14-deployment)
15. [Claude Code Implementation Order](#15-claude-code-implementation-order)

---

## 01 Project Overview & Goals

LuxeHomes Pakistan is a full-stack AI-powered real estate platform. Its core purpose is to autonomously convert website visitors into qualified leads using a multi-agent AI chatbot (Aria) — without any human agent involvement. The system operates 24/7, speaks Urdu and English, captures contact information naturally in conversation, scores leads by urgency, and notifies the sales team instantly via WhatsApp.

**Tagline:** "Your properties sell 24/7 — even while you sleep." — This is not a website with a chatbot. It is an autonomous real estate operating system.

### Goals & Priorities

| Goal | Description | Priority |
| :--- | :--- | :--- |
| Autonomous Lead Capture | Aria collects name, phone, email via natural conversation — no forms | P0 |
| Multi-Agent Specialization | Triage, Lead, Booking, Legal, FAQ agents with auto-handoffs | P0 |
| Voice AI (Urdu + English) | Bilingual real-time voice chatbot using gpt-realtime-1.5 | P0 |
| Property Search | Agents search DB and return matching listings mid-conversation | P0 |
| Admin CRM Dashboard | Kanban lead pipeline, scoring, quick actions | P1 |
| Lead Scoring | AI-calculated 0–100 score, auto-route to hot/warm/cold buckets | P1 |
| WhatsApp Drip | 7-day automated follow-up sequence for captured leads | P1 |
| ROI Calculator | Live investment calculator on every property detail page | P2 |
| Neighborhood Scores | Google Places API data: schools, hospitals, safety score | P2 |

### Architecture: Perception → Reasoning → Action
Inspired by the Digital FTE architecture. Every user message goes through Input Guardrails → Triage Agent → Specialist Agent → Function Tools → Database/Notifications → Response. The LLM never touches the database directly — it only calls Python function tools which interact with PostgreSQL.

---

## 02 Prerequisites & UV Setup

### Required Software
| Component | Version | Purpose |
| :--- | :--- | :--- |
| Python | 3.13+ | Backend runtime |
| uv | Latest | Package manager — replaces pip + venv |
| Node.js | v20+ LTS | Next.js frontend |
| PostgreSQL | 16+ | Primary database |
| Redis | 7+ | Session store, rate limiting |
| Git | Latest | Version control |
| OpenAI API Key | Paid plan | GPT-4o + gpt-realtime-1.5 access |
| Twilio Account | Pay-as-go | WhatsApp notifications |
| Resend Account | Free tier ok | Email notifications to admin |

### Backend Setup with uv (Run These Exact Commands)

```bash
# ■■ Step 1: Create backend project
uv init luxehomes-backend
cd luxehomes-backend

# ■■ Step 2: Core dependencies
uv add fastapi uvicorn[standard] python-dotenv
uv add openai-agents
uv add sqlalchemy asyncpg alembic
uv add pydantic-settings
uv add python-jose[cryptography] passlib[bcrypt]
uv add redis[hiredis]
uv add twilio resend
uv add python-multipart aiofiles

# ■■ Step 3: Dev dependencies
uv add --dev pytest pytest-asyncio httpx ruff mypy

# ■■ Step 4: Verify
uv run python --version # Should show Python 3.13.x
uv run uvicorn --version # Should show uvicorn version

# ■■ Step 5: Run dev server
uv run uvicorn main:app --reload --port 8000
```

### Frontend Setup (Next.js)

```bash
# ■■ In a separate folder (not inside backend)
npx create-next-app@latest luxehomes-frontend \
--typescript --tailwind --app --src-dir --import-alias '@/*'
cd luxehomes-frontend

# ■■ Install UI and animation dependencies
npm install framer-motion
npm install @radix-ui/react-dialog @radix-ui/react-dropdown-menu
npm install lucide-react
npm install next-auth
npm install axios
npm install @hello-pangea/dnd # Drag-and-drop for Kanban

# ■■ Google Fonts (in app/layout.tsx)
# Import: Cormorant_Garamond, DM_Sans, Playfair_Display
```

---

## 03 Complete Folder Structure

Create every file listed here, even if empty, before writing any code.

### Backend Structure
```text
luxehomes-backend/
├── pyproject.toml           # uv project config
├── uv.lock                  # Lockfile — always commit this
├── .env                     # Secrets — NEVER commit
├── .env.example             # Template — commit this
├── .gitignore
├── main.py                  # FastAPI app, mounts all routers
├── database.py              # Async engine, SessionLocal, Base
├── routers/
│   ├── __init__.py
│   ├── chat.py              # POST /api/chat
│   ├── voice.py             # WS /ws/voice/{session_id}
│   ├── properties.py        # GET /api/properties, /api/properties/{id}
│   ├── leads.py             # GET/POST /api/leads
│   ├── admin.py             # GET /api/admin/* (JWT protected)
│   └── auth.py              # POST /api/auth/login
├── agents/
│   ├── __init__.py
│   ├── context.py           # UserContext Pydantic model
│   ├── triage_agent.py      # Entry point — routes to specialists
│   ├── aria_agent.py        # Lead capture — collects name/phone/email
│   ├── property_agent.py    # Searches DB, returns listings
│   ├── booking_agent.py     # Schedules viewings (HITL)
│   ├── faq_agent.py         # Agency FAQs
│   ├── legal_agent.py       # NOC, title deed, stamp duty
│   └── voice_agent.py       # RealtimeAgent for voice
├── tools/
│   ├── __init__.py
│   ├── save_lead.py         # @function_tool — saves to DB
│   ├── search_properties.py # @function_tool — queries properties
│   ├── schedule_viewing.py  # @function_tool — needs_approval=True
│   ├── update_lead_status.py # @function_tool — admin updates
│   └── get_property_detail.py # @function_tool — single property
├── guardrails/
│   ├── __init__.py
│   ├── relevance_guard.py    # Input: blocks off-topic messages
│   └── output_safety_guard.py # Output: blocks sensitive data leaks
├── models/
│   ├── __init__.py
│   ├── lead.py              # SQLAlchemy Lead table
│   ├── property.py          # SQLAlchemy Property table
│   ├── appointment.py       # SQLAlchemy Appointment table
│   └── admin_user.py        # SQLAlchemy AdminUser table
├── schemas/
│   ├── __init__.py
│   ├── chat.py              # ChatRequest, ChatResponse Pydantic
│   ├── lead.py              # LeadCreate, LeadOut Pydantic
│   └── property.py          # PropertyOut Pydantic
└── services/
    ├── __init__.py
    ├── notifications.py     # WhatsApp + Email send functions
    ├── lead_scorer.py       # Score calculation logic
    └── drip_scheduler.py    # WhatsApp drip sequence manager
```

### Frontend Structure
```text
luxehomes-frontend/
└── src/
    ├── app/
    │   ├── layout.tsx       # Root layout — fonts, global styles
    │   ├── page.tsx         # Homepage
    │   ├── properties/
    │   │   ├── page.tsx     # Listings grid with filters
    │   │   └── [id]/page.tsx # Property detail + ROI calculator
    │   ├── about/page.tsx
    │   ├── contact/page.tsx
    │   └── admin/
    │       ├── layout.tsx   # Protected layout — auth check
    │       ├── page.tsx     # Dashboard overview
    │       ├── leads/page.tsx # Kanban lead pipeline
    │       └── analytics/page.tsx # Charts and insights
    ├── components/
    │   ├── ui/              # Reusable: Button, Card, Badge, Modal
    │   ├── layout/          # Navbar, Footer
    │   ├── property/
    │   │   ├── PropertyCard.tsx
    │   │   ├── PropertyGrid.tsx
    │   │   ├── PropertyFilters.tsx
    │   │   └── ROICalculator.tsx
    │   ├── chatbot/
    │   │   ├── ChatWidget.tsx # Floating text chatbot widget
    │   │   ├── VoiceWidget.tsx # Floating voice chatbot widget
    │   │   └── ChatMessage.tsx
    │   └── admin/
    │       ├── LeadKanban.tsx
    │       ├── LeadCard.tsx
    │       └── AnalyticsCharts.tsx
    ├── lib/
    │   ├── api.ts           # Axios instance, all API calls
    │   └── auth.ts          # NextAuth config
    ├── types/
    │   ├── property.ts
    │   └── lead.ts
    ├── public/
    │   └── images/
    ├── tailwind.config.ts
    └── next.config.ts
```

---

## 04 Environment Variables

Create `.env` in the backend root and `.env.example` with empty values.

### .env (luxehomes-backend/)
```env
# Database
DATABASE_URL=postgresql+asyncpg://postgres:password@localhost:5432/luxehomes
DATABASE_URL_SYNC=postgresql://postgres:password@localhost:5432/luxehomes

# Redis
REDIS_URL=redis://localhost:6379/0

# OpenAI
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
OPENAI_MODEL=gpt-4o
OPENAI_REALTIME_MODEL=gpt-realtime-1.5

# JWT Auth
SECRET_KEY=your-256-bit-secret-key-here-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60

# Twilio (WhatsApp)
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_WHATSAPP_FROM=whatsapp:+14155238886
AGENT_WHATSAPP_NUMBER=whatsapp:+923001234567

# Resend (Email)
RESEND_API_KEY=re_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
ADMIN_EMAIL=admin@luxehomes.pk
FROM_EMAIL=aria@luxehomes.pk

# App Config
APP_NAME=LuxeHomes Pakistan
FRONTEND_URL=http://localhost:3000
BACKEND_URL=http://localhost:8000
DEBUG=true
DRY_RUN=false # Set true during dev to skip real sends
```

### Settings Model (pydantic-settings)
`backend/config.py`
```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str
    REDIS_URL: str
    OPENAI_API_KEY: str
    OPENAI_MODEL: str = 'gpt-4o'
    OPENAI_REALTIME_MODEL: str = 'gpt-realtime-1.5'
    SECRET_KEY: str
    ALGORITHM: str = 'HS256'
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    TWILIO_ACCOUNT_SID: str
    TWILIO_AUTH_TOKEN: str
    TWILIO_WHATSAPP_FROM: str
    AGENT_WHATSAPP_NUMBER: str
    RESEND_API_KEY: str
    ADMIN_EMAIL: str
    FROM_EMAIL: str
    FRONTEND_URL: str = 'http://localhost:3000'
    DRY_RUN: bool = False

    class Config:
        env_file = '.env'

settings = Settings()
```

---

## 05 Database Schema

### Run Alembic Migrations
```bash
# Initialize Alembic (one time)
uv run alembic init alembic

# After defining all models in models/
uv run alembic revision --autogenerate -m 'initial_tables'
uv run alembic upgrade head
```

### database.py
```python
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from config import settings

engine = create_async_engine(settings.DATABASE_URL, echo=False)
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

class Base(DeclarativeBase):
    pass

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
```

### models/lead.py
```python
from sqlalchemy import Column, Integer, String, DateTime, Text
from datetime import datetime
from database import Base

class Lead(Base):
    __tablename__ = 'leads'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=True)
    email = Column(String(200), nullable=True)
    phone = Column(String(30), nullable=True)
    budget = Column(String(50), nullable=True) # '1.5-2 crore'
    location = Column(String(100), nullable=True) # 'DHA Phase 6'
    property_type = Column(String(50), nullable=True) # 'apartment'
    timeline = Column(String(50), nullable=True) # 'immediate'
    source = Column(String(30), default='chatbot') # 'voice'|'chatbot'
    status = Column(String(30), default='new') # new/contacted/closed
    score = Column(Integer, default=0) # 0-100
    notes = Column(Text, nullable=True)
    session_id = Column(String(100), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
```

### models/property.py
```python
from sqlalchemy import Column, Integer, String, DateTime, Text, Float, JSON, Boolean
from datetime import datetime
from database import Base

class Property(Base):
    __tablename__ = 'properties'
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    price_crore = Column(Float, nullable=False) # in PKR crore
    price_display = Column(String(50), nullable=False) # '1.5 Crore'
    bedrooms = Column(Integer, nullable=True)
    bathrooms = Column(Integer, nullable=True)
    area_sqft = Column(Integer, nullable=True)
    area_marla = Column(Float, nullable=True)
    city_area = Column(String(100), nullable=False) # 'DHA Phase 6'
    city = Column(String(50), default='Karachi')
    property_type = Column(String(50), nullable=False) # apartment/villa/plot
    purpose = Column(String(20), default='sale') # sale/rent
    status = Column(String(20), default='available') # available/sold
    is_featured = Column(Boolean, default=False)
    is_verified = Column(Boolean, default=False)
    images = Column(JSON, default=list) # list of image URLs
    amenities = Column(JSON, default=list) # ['pool','gym',...]
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
```

---

## 06 Backend — FastAPI Implementation

### main.py
```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from database import engine, Base
from routers import chat, voice, properties, leads, admin, auth
from config import settings

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(title='LuxeHomes API', lifespan=lifespan)

app.add_middleware(CORSMiddleware,
    allow_origins=[settings.FRONTEND_URL],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

app.include_router(auth.router, prefix='/api')
app.include_router(chat.router, prefix='/api')
app.include_router(properties.router, prefix='/api')
app.include_router(leads.router, prefix='/api')
app.include_router(admin.router, prefix='/api')
app.include_router(voice.router) # WebSocket — no /api prefix
```

### routers/chat.py — Main Chat Endpoint
```python
from fastapi import APIRouter, Depends, HTTPException
from agents import Runner
from agents.extensions.memory import SQLAlchemySession
from agents.exceptions import InputGuardrailTripwireTriggered
from agents.triage_agent import triage_agent
from agents.context import UserContext
from schemas.chat import ChatRequest, ChatResponse
from config import settings

router = APIRouter()

@router.post('/chat', response_model=ChatResponse)
async def chat(request: ChatRequest):
    # Session persists conversation across turns in PostgreSQL
    session = SQLAlchemySession(
        connection_string=settings.DATABASE_URL.replace('+asyncpg', ''),
        session_id=request.session_id,
    )
    context = UserContext(
        session_id=request.session_id,
        page_referrer=request.referrer or '/',
        viewed_property_ids=request.viewed_ids or [],
    )
    try:
        result = await Runner.run(
            triage_agent,
            input=request.message,
            context=context,
            session=session,
        )
        return ChatResponse(reply=result.final_output, session_id=request.session_id)
    except InputGuardrailTripwireTriggered:
        return ChatResponse(
            reply='I specialize in real estate! Ask me about properties, buying, or investing.',
            session_id=request.session_id,
        )
```

### schemas/chat.py
```python
from pydantic import BaseModel
from typing import Optional, List

class ChatRequest(BaseModel):
    message: str
    session_id: str # UUID from frontend cookie
    referrer: Optional[str] = None
    viewed_ids: Optional[List[int]] = []

class ChatResponse(BaseModel):
    reply: str
    session_id: str
    lead_captured: bool = False
```

---

## 07 OpenAI Agents SDK — All Agents

### agents/context.py — Shared Context Model
```python
from pydantic import BaseModel
from typing import Optional, List

class UserContext(BaseModel):
    session_id: str
    page_referrer: str = '/'
    viewed_property_ids: List[int] = []
    # Populated as Aria collects them:
    collected_name: Optional[str] = None
    collected_phone: Optional[str] = None
    collected_email: Optional[str] = None
    budget: Optional[str] = None
    location: Optional[str] = None
    property_type: Optional[str] = None
    timeline: Optional[str] = None
    detected_mood: str = 'neutral' # excited/hesitant/ready_to_buy
```

### agents/triage_agent.py — Entry Point
```python
from agents import Agent, handoff
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX
from guardrails.relevance_guard import real_estate_guardrail
from .aria_agent import aria_agent
from .booking_agent import booking_agent
from .faq_agent import faq_agent
from .legal_agent import legal_agent

triage_agent = Agent(
    name='Triage',
    instructions=f'''
{RECOMMENDED_PROMPT_PREFIX}
You are the first point of contact for LuxeHomes Pakistan.
Greet warmly (Assalam o Alaikum!) and determine intent:
- Buy/Rent/Invest/View property → hand off to Aria
- Schedule a viewing → hand off to Booking Agent
- Legal questions (NOC, title deed) → hand off to Legal Agent
- General agency questions → hand off to FAQ Agent
Never answer property questions yourself — always hand off.
''',
    handoffs=[
        handoff(aria_agent),
        handoff(booking_agent),
        handoff(faq_agent),
        handoff(legal_agent),
    ],
    input_guardrails=[real_estate_guardrail],
)
```

### agents/aria_agent.py — Lead Capture (Core Agent)
```python
from agents import Agent, RunContextWrapper
from tools.save_lead import save_lead
from tools.search_properties import search_properties
from tools.get_property_detail import get_property_detail
from .context import UserContext

def aria_instructions(ctx: RunContextWrapper[UserContext], agent: Agent) -> str:
    u = ctx.context
    known = []
    if u.collected_name: known.append(f'Name: {u.collected_name}')
    if u.collected_phone: known.append(f'Phone: {u.collected_phone}')
    if u.collected_email: known.append(f'Email: {u.collected_email}')
    if u.budget: known.append(f'Budget: {u.budget}')
    if u.location: known.append(f'Area: {u.location}')
    known_str = chr(10).join(known) if known else 'Nothing collected yet.'
    urdu_note = 'Respond in Urdu if user writes in Urdu or Roman Urdu.'
    return f'''
You are Aria, a warm real estate assistant for LuxeHomes Pakistan.
Your goal: help users find properties AND collect name, phone, email naturally.

ALREADY COLLECTED (DO NOT ASK AGAIN):
{known_str}

RULES:
1. Collect info ONE piece at a time — never ask multiple questions
2. Once you have name + phone + email → call save_lead IMMEDIATELY
3. Use search_properties when user mentions budget + area
4. Keep replies to 2-3 sentences max
5. Never mention you are AI unless directly asked
6. {urdu_note}

COLLECTION ORDER: intent → budget → location → name → phone → email
'''

aria_agent = Agent(
    name='Aria',
    instructions=aria_instructions, # Dynamic — updates each turn
    tools=[save_lead, search_properties, get_property_detail],
    model='gpt-4o',
)
```

### agents/booking_agent.py — Viewing Scheduler
```python
from agents import Agent
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX
from tools.schedule_viewing import schedule_viewing # needs_approval=True

booking_agent = Agent(
    name='Booking Agent',
    instructions=f'''
{RECOMMENDED_PROMPT_PREFIX}
You schedule property viewings for LuxeHomes clients.
ALWAYS confirm: lead name, property address, preferred date BEFORE calling schedule_viewing.
The tool requires human approval — tell the user their request is being confirmed and they will receive a call shortly.
''',
    tools=[schedule_viewing],
)
```

### Other Agents (faq_agent, legal_agent)

**agents/faq_agent.py**
```python
faq_agent = Agent(
    name='FAQ Agent',
    instructions='''
You answer general questions about LuxeHomes Pakistan:
- Office locations (Karachi, Lahore, Islamabad)
- Commission structure (2% buyer, 2% seller)
- Payment plans available (20/80, 10/90)
- Verification process (title deed, NOC, site visit)
- Contact: 0300-LUXEHOMES | info@luxehomes.pk
Keep answers brief. If they want to see properties, hand back to Triage.
''',
)
```

**agents/legal_agent.py**
```python
legal_agent = Agent(
    name='Legal Agent',
    instructions='''
You explain Pakistan real estate legal concepts simply:
- NOC (No Objection Certificate): required from relevant authority
- Title Deed (Fard): proof of ownership from PLRA/Revenue dept
- Stamp Duty: 2% of property value in Sindh
- Capital Value Tax (CVT): 2% for buyers
- Mutation (Intiqal): ownership transfer record
Always end with: For legal advice, consult a property lawyer.
''',
)
```

---

## 08 Function Tools

Docstrings are critical — the SDK generates tool schemas from them.

### tools/save_lead.py — Core Lead Capture Tool
```python
from agents import function_tool, RunContextWrapper
from database import AsyncSessionLocal
from models.lead import Lead
from services.notifications import notify_agent_whatsapp, notify_admin_email
from services.lead_scorer import calculate_score
from .context import UserContext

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

    score = calculate_score(budget, timeline, ctx.context.viewed_property_ids)

    async with AsyncSessionLocal() as db:
        lead = Lead(name=name, phone=phone, email=email,
                   budget=budget, location=location,
                   property_type=property_type, timeline=timeline,
                   source='chatbot', score=score,
                   session_id=ctx.context.session_id)
        db.add(lead)
        await db.commit()
        await db.refresh(lead)

    # Notify agent (async, don't await — fire and forget)
    import asyncio
    asyncio.create_task(notify_agent_whatsapp(name, phone, budget, location, score))
    asyncio.create_task(notify_admin_email(lead))

    return f'Thank you {name}! Our agent will call you at {phone} within 24 hours.'
```

### tools/search_properties.py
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

        query = query.limit(3) # Max 3 results for conversational flow
        result = await db.execute(query)
        props = result.scalars().all()

    if not props:
        return f'No properties found in {location} under {max_budget_crore} crore. Try nearby areas.'

    lines = []
    for p in props:
        verified = ' [VERIFIED]' if p.is_verified else ''
        lines.append(f'• {p.title}{verified} — {p.price_display} | '
                    f'{p.bedrooms} bed | {p.area_sqft} sqft | {p.city_area}')

    return 'Here are matching properties:\n' + '\n'.join(lines)
```

### tools/schedule_viewing.py — Human-in-the-Loop
```python
from agents import function_tool

@function_tool(needs_approval=True) # PAUSES run — admin must approve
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
        appt = Appointment(lead_name=lead_name, lead_phone=lead_phone,
                          property_title=property_title,
                          preferred_date=preferred_date, status='confirmed')
        db.add(appt)
        await db.commit()

    return f'Viewing confirmed for {lead_name} at {property_title} on {preferred_date}.'
```

### services/lead_scorer.py
```python
def calculate_score(budget: str, timeline: str, viewed_ids: list) -> int:
    score = 0
    # Budget signal
    try:
        amount = float(budget.split('-')[0].replace(' crore','').strip())
        if amount >= 3: score += 25
        elif amount >= 1: score += 15
        else: score += 5
    except: pass

    # Timeline urgency
    tl = (timeline or '').lower()
    if 'immediate' in tl or 'asap' in tl: score += 30
    elif '1 month' in tl or '2 month' in tl: score += 20
    elif '3 month' in tl: score += 10

    # Engagement — viewed properties
    if len(viewed_ids) >= 5: score += 20
    elif len(viewed_ids) >= 2: score += 10

    return min(score, 100)

def score_label(score: int) -> str:
    if score >= 75: return '■ HOT — Call within 1 hour'
    if score >= 50: return '■ WARM — Call within 24 hours'
    return '■ COLD — Add to WhatsApp drip'
```

---

## 09 Guardrails

### guardrails/relevance_guard.py — Input Guardrail
```python
from pydantic import BaseModel
from agents import (
    Agent, GuardrailFunctionOutput, RunContextWrapper,
    Runner, input_guardrail,
)

class RelevanceCheck(BaseModel):
    is_real_estate_related: bool
    reason: str

# Cheap fast model for checking — saves GPT-4o tokens
relevance_checker = Agent(
    name='RelevanceChecker',
    instructions='''
Check if the message relates to: real estate, property buying/renting/selling,
investing, home loans, legal property questions, or agency services.
Return false for: homework, recipes, coding, politics, medical, etc.
''',
    output_type=RelevanceCheck,
    model='gpt-4o-mini', # Cheap model for guardrail
)

@input_guardrail
async def real_estate_guardrail(
    ctx: RunContextWrapper, agent: Agent, input: str
) -> GuardrailFunctionOutput:
    result = await Runner.run(relevance_checker, input, context=ctx.context)
    return GuardrailFunctionOutput(
        output_info=result.final_output,
        tripwire_triggered=not result.final_output.is_real_estate_related,
    )
```

---

## 10 Voice Agent — gpt-realtime-1.5

The voice agent uses the OpenAI Realtime API over WebSocket. Audio streams bidirectionally between the browser and FastAPI, FastAPI relays to OpenAI. The API key is the same standard OpenAI key — no extra setup.

### routers/voice.py — WebSocket Endpoint
```python
import asyncio
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from agents.realtime import RealtimeAgent, RealtimeRunner
from tools.save_lead import save_lead
from tools.search_properties import search_properties

router = APIRouter()

aria_voice = RealtimeAgent(
    name='Aria Voice',
    instructions='''
You are Aria, a bilingual real estate voice assistant for LuxeHomes Pakistan.
VOICE RULES (critical):
- Max 2 sentences per response — this is voice, not text
- Never list more than 2 properties at once
- No bullet points, no markdown, natural speech only
- If user speaks Urdu or Roman Urdu → respond in Urdu
- Collect name, phone, email one at a time naturally
- Call save_lead immediately when all 3 are collected

START: 'Assalam o Alaikum! LuxeHomes mein aap ka swaagat hai.
Main Aria hoon. Aap kya dhundh rahe hain — kharidna, kiraye par lena, ya invest karna?'
''',
    tools=[save_lead, search_properties],
)

@router.websocket('/ws/voice/{session_id}')
async def voice_ws(websocket: WebSocket, session_id: str):
    await websocket.accept()
    runner = RealtimeRunner(
        starting_agent=aria_voice,
        config={
            'model_settings': {
                'model_name': 'gpt-realtime-1.5',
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

    async with runner.run() as session:
        async def from_browser():
            async for audio_bytes in websocket.iter_bytes():
                await session.send_audio(audio_bytes)

        async def to_browser():
            async for event in session:
                if event.type == 'audio_delta':
                    await websocket.send_bytes(event.audio)
                elif event.type == 'tool_call_completed':
                    if event.tool_name == 'save_lead':
                        await websocket.send_json({'event': 'lead_captured'})
        try:
            await asyncio.gather(from_browser(), to_browser())
        except WebSocketDisconnect:
            pass
```

---

## 11 Frontend — Next.js Implementation

### tailwind.config.ts — Custom Theme
```typescript
const config = {
  theme: {
    extend: {
      colors: {
        dark: '#0F0F1A',
        dark2: '#1A1A2E',
        gold: '#C9A96E',
        lgold: '#E8D5B0',
        cream: '#FAF8F4',
        muted: '#7A7A8C',
      },
      fontFamily: {
        heading: ['Cormorant Garamond', 'serif'],
        body: ['DM Sans', 'sans-serif'],
        display: ['Playfair Display', 'serif'],
      },
    },
  },
}
```

### components/chatbot/ChatWidget.tsx — Floating Text Chatbot
```typescript
'use client'
import { useState, useEffect, useRef } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import axios from 'axios'

export default function ChatWidget() {
  const [open, setOpen] = useState(false)
  const [messages, setMessages] = useState([{
    role: 'bot',
    text: 'Assalam o Alaikum! I am Aria from LuxeHomes. How can I help you today?'
  }])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const [leadCaptured, setLeadCaptured] = useState(false)
  const sessionId = useRef(crypto.randomUUID())
  const bottomRef = useRef(null)

  // Auto-open after 8 seconds on property page
  useEffect(() => {
    const timer = setTimeout(() => {
      if (window.location.pathname.includes('/properties/')) setOpen(true)
    }, 8000)
    return () => clearTimeout(timer)
  }, [])

  const send = async () => {
    if (!input.trim()) return
    const userMsg = input
    setInput('')
    setMessages(m => [...m, { role: 'user', text: userMsg }])
    setLoading(true)
    try {
      const { data } = await axios.post('/api/chat', {
        message: userMsg,
        session_id: sessionId.current,
        referrer: window.location.pathname,
      })
      setMessages(m => [...m, { role: 'bot', text: data.reply }])
      if (data.lead_captured) setLeadCaptured(true)
    } finally { setLoading(false) }
  }

  return (
    <div className='fixed bottom-6 right-6 z-50'>
      <button onClick={() => setOpen(o => !o)}
        className='w-14 h-14 rounded-full bg-gold text-dark shadow-lg'>
        ■
      </button>
      <AnimatePresence>
        {open && (
          <motion.div initial={{ opacity:0, y:20 }} animate={{ opacity:1, y:0 }}
            exit={{ opacity:0, y:20 }}
            className='absolute bottom-16 right-0 w-80 bg-dark2
            border border-gold/20 rounded-2xl shadow-2xl'>
            {/* Messages, input, send button here */}
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  )
}
```

### components/chatbot/VoiceWidget.tsx — Voice Button
```typescript
'use client'
import { useState, useRef } from 'react'

export default function VoiceWidget() {
  const [connected, setConnected] = useState(false)
  const [status, setStatus] = useState('Tap mic to talk to Aria')
  const wsRef = useRef(null)
  const audioCtxRef = useRef(null)

  const start = async () => {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true })
    audioCtxRef.current = new AudioContext({ sampleRate: 24000 })
    const sessionId = crypto.randomUUID()
    wsRef.current = new WebSocket(`ws://localhost:8000/ws/voice/${sessionId}`)

    wsRef.current.onopen = () => {
      setConnected(true)
      setStatus('Aria is listening...')
    }

    wsRef.current.onmessage = async (e) => {
      if (e.data instanceof Blob) {
        // Play Aria's voice response
        const buf = await e.data.arrayBuffer()
        const audioBuf = await audioCtxRef.current.decodeAudioData(buf)
        const src = audioCtxRef.current.createBufferSource()
        src.buffer = audioBuf
        src.connect(audioCtxRef.current.destination)
        src.start()
        setStatus('Aria is speaking...')
        src.onended = () => setStatus('Your turn — speak now')
      } else {
        const d = JSON.parse(e.data)
        if (d.event === 'lead_captured') setStatus('■ Details saved!')
      }
    }

    // Capture mic → send PCM16 to backend
    const source = audioCtxRef.current.createMediaStreamSource(stream)
    const processor = audioCtxRef.current.createScriptProcessor(4096, 1, 1)
    processor.onaudioprocess = (e) => {
      if (wsRef.current?.readyState !== WebSocket.OPEN) return
      const input = e.inputBuffer.getChannelData(0)
      const pcm = new Int16Array(input.length)
      for (let i = 0; i < input.length; i++)
        pcm[i] = Math.max(-32768, Math.min(32767, input[i] * 32768))
      wsRef.current.send(pcm.buffer)
    }
    source.connect(processor)
    processor.connect(audioCtxRef.current.destination)
  }

  const stop = () => {
    wsRef.current?.close()
    audioCtxRef.current?.close()
    setConnected(false)
    setStatus('Tap mic to talk to Aria')
  }

  return (
    <div className='fixed bottom-24 right-6 z-50'>
      <button onClick={connected ? stop : start}
        className={`w-12 h-12 rounded-full shadow-lg text-lg
        ${connected ? 'bg-red-600' : 'bg-gold text-dark'}`}>
        {connected ? '■' : '■'}
      </button>
      <p className='text-xs text-muted mt-1 text-center w-12'>{status}</p>
    </div>
  )
}
```

---

## 12 Admin Dashboard & CRM

### API Endpoints for Admin
| Method | Endpoint | Description |
| :--- | :--- | :--- |
| GET | /api/admin/leads | All leads, filterable by status/score/date |
| PATCH | /api/admin/leads/{id} | Update lead status (contacted/closed) |
| GET | /api/admin/leads/{id} | Single lead with full chat history |
| GET | /api/admin/analytics | Aggregated stats for dashboard charts |
| POST | /api/admin/leads/{id}/approve | Approve pending viewing (HITL) |
| GET | /api/admin/pending-approvals | List all paused HITL tool calls |
| POST | /api/admin/export-leads | Export filtered leads as CSV |
| GET | /api/properties | All properties (public) |
| POST | /api/admin/properties | Add new listing (admin only) |
| PATCH | /api/admin/properties/{id} | Update listing |

### Lead Score Routing Rules
| Score | Label | Action | Time Limit |
| :--- | :--- | :--- | :--- |
| 75–100 | ■ HOT | Phone call by agent | Within 1 hour |
| 50–74 | ■ WARM | WhatsApp message + schedule call | Within 24 hours |
| 25–49 | ■ COLD | Add to 7-day WhatsApp drip | Automated |
| 0–24 | ■ COLD | Email newsletter list | Automated |

### Kanban Pipeline States
- **New** — Just captured by Aria. Score calculated. Agent not yet notified.
- **Notified** — Agent received WhatsApp notification. Awaiting call.
- **Contacted** — Agent made first contact. Notes added.
- **Viewing Scheduled** — Property viewing booked. HITL approved.
- **Negotiating** — Price discussion in progress.
- **Closed — Won** — Deal completed.
- **Closed — Lost** — Did not proceed. Reason noted.

---

## 13 Notifications & Drip Automation

### services/notifications.py
```python
from twilio.rest import Client
import resend
from config import settings

twilio_client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)

async def notify_agent_whatsapp(
    name: str, phone: str, budget: str, location: str, score: int
) -> None:
    if settings.DRY_RUN:
        print(f'[DRY RUN] WhatsApp to agent: {name} | {phone} | score {score}')
        return
    from services.lead_scorer import score_label
    label = score_label(score)
    msg = (f'■ NEW LEAD — LuxeHomes\n'
           f'Name: {name}\nPhone: {phone}\n'
           f'Budget: {budget}\nArea: {location}\n'
           f'Score: {score}/100 ({label})')
    twilio_client.messages.create(
        from_=settings.TWILIO_WHATSAPP_FROM,
        to=settings.AGENT_WHATSAPP_NUMBER,
        body=msg,
    )

async def notify_admin_email(lead) -> None:
    if settings.DRY_RUN:
        print(f'[DRY RUN] Email to admin: {lead.name}')
        return
    resend.api_key = settings.RESEND_API_KEY
    resend.Emails.send({
        'from': settings.FROM_EMAIL,
        'to': settings.ADMIN_EMAIL,
        'subject': f'New Lead: {lead.name} — Score {lead.score}/100',
        'html': f'<h2>New Lead Captured</h2>'
                f'<p>Name: {lead.name}<br>Phone: {lead.phone}<br>'
                f'Email: {lead.email}<br>Budget: {lead.budget}</p>',
    })
```

### WhatsApp Drip Sequence (7-Day)
| Day | Trigger | Message Template |
| :--- | :--- | :--- |
| 0 | Lead captured | Hi [Name]! Aria here from LuxeHomes ■ I've noted your interest in [Area]. Our agent will call shortly. |
| 1 | No response | Good morning [Name]! We have 2 new listings in [Area] matching your budget. Want details? |
| 3 | Still no response | [Name], our agent [Agent] is available this weekend for a viewing. Interested? |
| 5 | Still no response | Prices in [Area] rose 3% this week [Name]. Properties in your range are moving fast. |
| 7 | Final follow-up | Last message from LuxeHomes [Name]. Reply STOP to unsubscribe or YES to keep getting updates. |

---

## 14 Deployment

### Frontend — Vercel
```bash
# Push frontend to GitHub, then connect to Vercel
# Set these environment variables in Vercel dashboard:
NEXT_PUBLIC_API_URL=https://api.luxehomes.pk
NEXT_PUBLIC_WS_URL=wss://api.luxehomes.pk
NEXTAUTH_SECRET=your-nextauth-secret
NEXTAUTH_URL=https://luxehomes.pk
```

### Backend — Railway
`railway.toml` in backend root:
```toml
[build]
builder = 'nixpacks'

[deploy]
startCommand = 'uv run uvicorn main:app --host 0.0.0.0 --port $PORT'
healthcheckPath = '/health'
```
*Note: Add all .env values to Railway environment variables. Railway auto-provisions PostgreSQL and Redis add-ons.*

### Health Check Endpoint (add to main.py)
```python
@app.get('/health')
async def health():
    return {'status': 'ok', 'service': 'LuxeHomes API'}
```

---

## 15 Claude Code — Implementation Order

Follow this exact order. Each step builds on the previous one. Do NOT skip ahead. Verify each step works before moving to the next.

1.  **UV Setup + Folder Structure:** Run all uv commands from Section 02. Create every folder and empty `__init__.py` file from Section 03.
2.  **Environment + Config:** Create `.env` from Section 04 template. Create `config.py` with Settings model. Verify `uv run python -c 'from config import settings; print(settings.APP_NAME)'` works.
3.  **Database Models + Alembic:** Create all 4 models (`lead.py`, `property.py`, `appointment.py`, `admin_user.py`). Run `alembic init`, autogenerate, upgrade head. Verify tables created.
4.  **FastAPI Main + Health Check:** Create `main.py` with just the health endpoint. Run `uv run uvicorn main:app --reload`. Hit `/health` — confirm 200 OK.
5.  **Properties Router:** Implement `routers/properties.py` with `GET /api/properties`. Seed 5-10 sample properties directly in DB. Test the endpoint returns JSON.
6.  **Function Tools:** Implement all `tools/` files: `save_lead`, `search_properties`, `get_property_detail`, `schedule_viewing`. Test each tool function directly with `uv run python`.
7.  **Context + Agents:** Implement `agents/context.py` then all agent files. Start with `aria_agent.py`, then `faq_agent.py`, then `triage_agent.py` last.
8.  **Guardrails:** Implement `guardrails/relevance_guard.py`. Attach to `triage_agent`. Test with off-topic message — confirm tripwire fires.
9.  **Chat Router + Session:** Implement `routers/chat.py`. Test `POST /api/chat` with Postman/httpx. Send 5 messages in sequence, verify session memory works.
10. **Lead Scorer + Notifications:** Implement `services/lead_scorer.py` and `services/notifications.py` with `DRY_RUN=true`. Trigger a full lead capture flow — verify lead saved in DB and console shows DRY RUN logs.
11. **Admin Router + Auth:** Implement `routers/auth.py` (JWT login) and `routers/admin.py`. Test protected endpoints with JWT token.
12. **Voice Agent WebSocket:** Implement `routers/voice.py` with `RealtimeAgent`. Test WebSocket connection using a simple browser HTML page first, then integrate `VoiceWidget.tsx`.
13. **Next.js Frontend:** Scaffold all pages from Section 11 structure. Implement `ChatWidget.tsx` and `VoiceWidget.tsx`. Connect to backend with axios.
14. **Admin Dashboard UI:** Implement `LeadKanban.tsx` with drag-and-drop. Connect to `GET /api/admin/leads`. Add quick action buttons.
15. **End-to-End Test:** Run full flow: open chatbot → chat → Aria collects info → `save_lead` fires → check DB → check WhatsApp dry run log → check admin dashboard shows new lead with score.
16. **Deploy:** Deploy backend to Railway. Deploy frontend to Vercel. Update all environment variables. Test production voice WebSocket with `wss://`.

---

**CRITICAL NOTE:** Always use `uv run` instead of `python` or `pip`. Never install packages with `pip` — always use `uv add`. Commit `uv.lock` to git. Never commit `.env`. Set `DRY_RUN=true` during all development — switch to false only in production.

**For Claude Code:** Read this entire document before writing a single line of code. Follow Section 15 implementation order strictly. Every file path, variable name, function signature, and agent instruction in this document is the source of truth — do not deviate without explicit instruction.

*LuxeHomes Pakistan — Master Blueprint v1.0 · 2026 · Confidential*
