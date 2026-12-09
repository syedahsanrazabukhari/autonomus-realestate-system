---
name: luxehomes-endpoint-builder
description: Create new FastAPI endpoints for the LuxeHomes backend following project patterns. Use this skill when the user wants to add new API routes, create REST endpoints, build admin dashboard APIs, implement authentication-protected routes, add WebSocket endpoints, or extend the backend API surface. Also use when adding CORS configuration, request validation, or response models.
---

# LuxeHomes FastAPI Endpoint Builder

Build new FastAPI endpoints that follow the LuxeHomes architecture: async operations, proper error handling, JWT authentication for admin routes, CORS configuration, and Pydantic validation.

## When to Use This Skill

- Creating new API endpoints (GET, POST, PATCH, DELETE)
- Building admin dashboard APIs (protected with JWT)
- Adding WebSocket endpoints for real-time features
- Implementing file upload/download endpoints
- Creating public vs protected route patterns
- Adding request/response validation with Pydantic

## Core Endpoint Patterns

### 1. Router Structure

Every router follows this pattern:

```python
# backend/routers/example.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from schemas.example import ExampleRequest, ExampleResponse
from models.example import Example

router = APIRouter()

@router.get('/example', response_model=list[ExampleResponse])
async def list_examples(db: AsyncSession = Depends(get_db)):
    '''List all examples.'''
    # Implementation
    pass

@router.post('/example', response_model=ExampleResponse, status_code=status.HTTP_201_CREATED)
async def create_example(
    request: ExampleRequest,
    db: AsyncSession = Depends(get_db)
):
    '''Create a new example.'''
    # Implementation
    pass
```

**Router registration** (in `main.py`):

```python
from routers import example

app.include_router(example.router, prefix='/api')
```

### 2. Public Endpoints (No Auth)

Public endpoints are accessible to anyone (frontend, mobile app, etc.):

```python
# backend/routers/properties.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from database import get_db
from models.property import Property
from schemas.property import PropertyOut

router = APIRouter()

@router.get('/properties', response_model=list[PropertyOut])
async def get_properties(
    city: str | None = None,
    max_price: float | None = None,
    bedrooms: int | None = None,
    skip: int = 0,
    limit: int = 20,
    db: AsyncSession = Depends(get_db)
):
    '''Get list of available properties with optional filters.
    
    Query params:
    - city: Filter by city name
    - max_price: Maximum price in crore
    - bedrooms: Number of bedrooms
    - skip: Pagination offset (default 0)
    - limit: Max results (default 20, max 100)
    '''
    query = select(Property).where(Property.status == 'available')
    
    if city:
        query = query.where(Property.city.ilike(f'%{city}%'))
    if max_price:
        query = query.where(Property.price_crore <= max_price)
    if bedrooms:
        query = query.where(Property.bedrooms == bedrooms)
    
    query = query.offset(skip).limit(min(limit, 100))
    result = await db.execute(query)
    properties = result.scalars().all()
    
    return properties

@router.get('/properties/{property_id}', response_model=PropertyOut)
async def get_property(
    property_id: int,
    db: AsyncSession = Depends(get_db)
):
    '''Get single property by ID.'''
    result = await db.execute(
        select(Property).where(Property.id == property_id)
    )
    property = result.scalar_one_or_none()
    
    if not property:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Property {property_id} not found'
        )
    
    return property
```

**Public endpoint guidelines:**
- No authentication required
- Use query parameters for filtering
- Implement pagination (skip/limit)
- Return 404 for missing resources
- Validate and sanitize all inputs
- Rate limit if needed (via middleware)

### 3. Protected Endpoints (JWT Auth)

Admin endpoints require JWT authentication:

```python
# backend/routers/admin.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from database import get_db
from models.lead import Lead
from models.admin_user import AdminUser
from schemas.lead import LeadOut, LeadUpdate
from services.auth import get_current_admin

router = APIRouter()

@router.get('/admin/leads', response_model=list[LeadOut])
async def get_leads(
    status_filter: str | None = None,
    min_score: int | None = None,
    skip: int = 0,
    limit: int = 50,
    db: AsyncSession = Depends(get_db),
    current_admin: AdminUser = Depends(get_current_admin)  # JWT auth
):
    '''Get all leads with optional filters. Admin only.'''
    query = select(Lead)
    
    if status_filter:
        query = query.where(Lead.status == status_filter)
    if min_score:
        query = query.where(Lead.score >= min_score)
    
    query = query.order_by(Lead.created_at.desc()).offset(skip).limit(limit)
    result = await db.execute(query)
    leads = result.scalars().all()
    
    return leads

@router.patch('/admin/leads/{lead_id}', response_model=LeadOut)
async def update_lead(
    lead_id: int,
    update: LeadUpdate,
    db: AsyncSession = Depends(get_db),
    current_admin: AdminUser = Depends(get_current_admin)
):
    '''Update lead status or notes. Admin only.'''
    result = await db.execute(
        select(Lead).where(Lead.id == lead_id)
    )
    lead = result.scalar_one_or_none()
    
    if not lead:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Lead {lead_id} not found'
        )
    
    # Update fields
    if update.status:
        lead.status = update.status
    if update.notes:
        lead.notes = update.notes
    
    await db.commit()
    await db.refresh(lead)
    
    return lead

@router.get('/admin/analytics')
async def get_analytics(
    db: AsyncSession = Depends(get_db),
    current_admin: AdminUser = Depends(get_current_admin)
):
    '''Get dashboard analytics. Admin only.'''
    # Total leads
    total_leads = await db.scalar(select(func.count(Lead.id)))
    
    # Leads by status
    new_leads = await db.scalar(
        select(func.count(Lead.id)).where(Lead.status == 'new')
    )
    contacted = await db.scalar(
        select(func.count(Lead.id)).where(Lead.status == 'contacted')
    )
    closed = await db.scalar(
        select(func.count(Lead.id)).where(Lead.status.in_(['closed_won', 'closed_lost']))
    )
    
    # Average score
    avg_score = await db.scalar(select(func.avg(Lead.score)))
    
    return {
        'total_leads': total_leads,
        'new_leads': new_leads,
        'contacted': contacted,
        'closed': closed,
        'avg_score': round(avg_score, 1) if avg_score else 0,
    }
```

**JWT authentication setup** (in `services/auth.py`):

```python
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthCredentials
from jose import JWTError, jwt
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from database import get_db
from models.admin_user import AdminUser
from config import settings

security = HTTPBearer()

async def get_current_admin(
    credentials: HTTPAuthCredentials = Depends(security),
    db: AsyncSession = Depends(get_db)
) -> AdminUser:
    '''Verify JWT token and return current admin user.'''
    token = credentials.credentials
    
    try:
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM]
        )
        admin_id: int = payload.get('sub')
        if admin_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail='Invalid authentication credentials'
            )
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail='Invalid authentication credentials'
        )
    
    result = await db.execute(
        select(AdminUser).where(AdminUser.id == admin_id)
    )
    admin = result.scalar_one_or_none()
    
    if admin is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail='Admin user not found'
        )
    
    return admin
```

**Protected endpoint guidelines:**
- Always use `Depends(get_current_admin)` for admin routes
- Return 401 for invalid/missing tokens
- Return 403 for valid tokens but insufficient permissions
- Log admin actions for audit trail
- Validate admin has permission for the specific action

### 4. Chat Endpoint (Agent Integration)

The chat endpoint integrates with the OpenAI Agents SDK:

```python
# backend/routers/chat.py
from fastapi import APIRouter, HTTPException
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
    '''Process chat message through agent system.'''
    # Session persists conversation across turns
    session = SQLAlchemySession(
        connection_string=settings.DATABASE_URL.replace('+asyncpg', ''),
        session_id=request.session_id,
    )
    
    # Build context from request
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
        return ChatResponse(
            reply=result.final_output,
            session_id=request.session_id
        )
    except InputGuardrailTripwireTriggered:
        return ChatResponse(
            reply='I specialize in real estate! Ask me about properties, buying, or investing.',
            session_id=request.session_id,
        )
    except Exception as e:
        # Log error but don't expose details to user
        print(f'Chat error: {e}')
        return ChatResponse(
            reply='Sorry, I encountered an error. Please try again.',
            session_id=request.session_id,
        )
```

**Chat endpoint guidelines:**
- Use SQLAlchemySession for conversation persistence
- Build UserContext from request data
- Catch guardrail exceptions and return friendly messages
- Catch general exceptions and log them (don't expose to user)
- Return session_id so frontend can maintain conversation

### 5. WebSocket Endpoint (Voice Agent)

WebSocket endpoints handle real-time bidirectional communication:

```python
# backend/routers/voice.py
import asyncio
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from agents.realtime import RealtimeAgent, RealtimeRunner
from tools.save_lead import save_lead
from tools.search_properties import search_properties

router = APIRouter()

aria_voice = RealtimeAgent(
    name='Aria Voice',
    instructions='''
You are Aria, bilingual voice assistant for LuxeHomes Pakistan.
VOICE RULES: Max 2 sentences per response, no markdown, natural speech only.
''',
    tools=[save_lead, search_properties],
)

@router.websocket('/ws/voice/{session_id}')
async def voice_ws(websocket: WebSocket, session_id: str):
    '''WebSocket endpoint for real-time voice chat.'''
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
            '''Receive audio from browser and send to OpenAI.'''
            try:
                async for audio_bytes in websocket.iter_bytes():
                    await session.send_audio(audio_bytes)
            except WebSocketDisconnect:
                pass
        
        async def to_browser():
            '''Receive audio from OpenAI and send to browser.'''
            try:
                async for event in session:
                    if event.type == 'audio_delta':
                        await websocket.send_bytes(event.audio)
                    elif event.type == 'tool_call_completed':
                        if event.tool_name == 'save_lead':
                            await websocket.send_json({'event': 'lead_captured'})
            except WebSocketDisconnect:
                pass
        
        try:
            await asyncio.gather(from_browser(), to_browser())
        except WebSocketDisconnect:
            pass
```

**WebSocket guidelines:**
- Accept connection with `await websocket.accept()`
- Use `asyncio.gather()` for bidirectional communication
- Handle `WebSocketDisconnect` gracefully
- Send JSON for events, bytes for audio/binary data
- Clean up resources on disconnect

### 6. Request/Response Schemas

Use Pydantic models for validation:

```python
# backend/schemas/chat.py
from pydantic import BaseModel, Field
from typing import Optional

class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=2000)
    session_id: str = Field(..., min_length=1)
    referrer: Optional[str] = None
    viewed_ids: Optional[list[int]] = []

class ChatResponse(BaseModel):
    reply: str
    session_id: str
    lead_captured: bool = False
```

```python
# backend/schemas/lead.py
from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional

class LeadCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    email: EmailStr
    phone: str = Field(..., pattern=r'^03\d{9}$')  # Pakistani mobile format
    budget: str
    location: str
    property_type: str
    timeline: str

class LeadUpdate(BaseModel):
    status: Optional[str] = None
    notes: Optional[str] = None

class LeadOut(BaseModel):
    id: int
    name: str
    email: str
    phone: str
    budget: str
    location: str
    property_type: str
    timeline: str
    status: str
    score: int
    created_at: datetime
    
    class Config:
        from_attributes = True  # For SQLAlchemy models
```

**Schema guidelines:**
- Use `Field()` for validation (min_length, max_length, pattern)
- Use `EmailStr` for email validation
- Use `Optional[]` for nullable fields
- Set `from_attributes = True` for SQLAlchemy model conversion
- Keep request/response schemas separate (different validation rules)

### 7. Error Handling

Handle errors consistently across all endpoints:

```python
from fastapi import HTTPException, status

# 404 Not Found
if not resource:
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f'Resource {resource_id} not found'
    )

# 400 Bad Request
if invalid_input:
    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail='Invalid input: budget must be positive'
    )

# 401 Unauthorized
if not authenticated:
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail='Authentication required'
    )

# 403 Forbidden
if not authorized:
    raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail='Insufficient permissions'
    )

# 500 Internal Server Error (catch-all)
try:
    # risky operation
    pass
except Exception as e:
    # Log the error
    print(f'Error: {e}')
    raise HTTPException(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        detail='An error occurred processing your request'
    )
```

## Endpoint Creation Checklist

When creating a new endpoint, verify:

- [ ] Router is created in `backend/routers/`
- [ ] Router is registered in `main.py` with correct prefix
- [ ] Request/response schemas are defined in `backend/schemas/`
- [ ] Async database operations use `Depends(get_db)`
- [ ] Admin endpoints use `Depends(get_current_admin)`
- [ ] Error handling returns appropriate status codes
- [ ] Input validation is implemented (Pydantic + manual checks)
- [ ] CORS is configured in `main.py` if needed
- [ ] Endpoint is tested with sample requests

## Testing Your Endpoint

After creating an endpoint, test it:

1. **Start the server**: `uv run uvicorn main:app --reload`
2. **Test with curl**:
   ```bash
   curl -X POST http://localhost:8000/api/chat \
     -H "Content-Type: application/json" \
     -d '{"message": "Hello", "session_id": "test-123"}'
   ```
3. **Test with httpx** (Python):
   ```python
   import httpx
   import asyncio
   
   async def test():
       async with httpx.AsyncClient() as client:
           response = await client.post(
               'http://localhost:8000/api/chat',
               json={'message': 'Hello', 'session_id': 'test-123'}
           )
           print(response.json())
   
   asyncio.run(test())
   ```
4. **Check FastAPI docs**: Visit `http://localhost:8000/docs` for interactive testing

## Common Pitfalls

**Don't:**
- Forget to register router in `main.py`
- Use sync functions for database operations (use async)
- Expose internal errors to users (catch and return friendly messages)
- Skip input validation (always validate)
- Forget authentication on admin endpoints

**Do:**
- Use Pydantic for request/response validation
- Return appropriate HTTP status codes
- Handle database sessions properly (use Depends)
- Log errors for debugging
- Test both success and error cases

## File Locations

- Routers: `backend/routers/`
- Schemas: `backend/schemas/`
- Main app: `backend/main.py`
- Auth utilities: `backend/services/auth.py`
- Database dependency: `backend/database.py`

## Example: Creating a Property Analytics Endpoint

```python
# backend/routers/analytics.py
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from database import get_db
from models.property import Property
from models.lead import Lead
from models.admin_user import AdminUser
from services.auth import get_current_admin

router = APIRouter()

@router.get('/admin/analytics/properties')
async def get_property_analytics(
    db: AsyncSession = Depends(get_db),
    current_admin: AdminUser = Depends(get_current_admin)
):
    '''Get property analytics for admin dashboard.'''
    # Total properties
    total = await db.scalar(select(func.count(Property.id)))
    
    # Available vs sold
    available = await db.scalar(
        select(func.count(Property.id)).where(Property.status == 'available')
    )
    sold = await db.scalar(
        select(func.count(Property.id)).where(Property.status == 'sold')
    )
    
    # Average price by type
    result = await db.execute(
        select(
            Property.property_type,
            func.avg(Property.price_crore).label('avg_price')
        ).group_by(Property.property_type)
    )
    avg_by_type = {row.property_type: round(row.avg_price, 2) for row in result}
    
    # Most viewed properties (based on lead interest)
    result = await db.execute(
        select(
            Property.id,
            Property.title,
            func.count(Lead.id).label('interest_count')
        )
        .join(Lead, Property.city_area == Lead.location)
        .group_by(Property.id, Property.title)
        .order_by(func.count(Lead.id).desc())
        .limit(5)
    )
    top_properties = [
        {'id': row.id, 'title': row.title, 'interest_count': row.interest_count}
        for row in result
    ]
    
    return {
        'total_properties': total,
        'available': available,
        'sold': sold,
        'avg_price_by_type': avg_by_type,
        'top_properties': top_properties,
    }
```

Register in `main.py`:

```python
from routers import analytics

app.include_router(analytics.router, prefix='/api')
```

## Next Steps After Creating an Endpoint

1. **Create router file** in `backend/routers/`
2. **Create schemas** in `backend/schemas/` if needed
3. **Register router** in `main.py`
4. **Test with curl/httpx** to verify it works
5. **Check FastAPI docs** at `/docs` for interactive testing
6. **Update frontend** to call the new endpoint
7. **Add to documentation** if this is a public API

---

Remember: Endpoints are the interface between your frontend and backend. Keep them simple, well-validated, and properly documented. Use FastAPI's automatic docs (`/docs`) to verify your endpoint schemas are correct.
