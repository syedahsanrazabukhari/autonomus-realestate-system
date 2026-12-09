# LuxeHomes Agent System

## Overview

The LuxeHomes backend uses the **OpenAI Agents SDK** to power an intelligent multi-agent system for real estate lead capture and customer service.

## Architecture

```
User Message
    ↓
Triage Agent (with relevance guardrail)
    ↓
Routes to specialist:
    → Aria Agent (lead capture + property search)
    → Booking Agent (schedule viewings)
    → Legal Agent (NOC, title deed, legal questions)
    → FAQ Agent (company info, commission, payment plans)
```

## Agent Definitions

All agents are defined in `agent_definitions/`:

### 1. Triage Agent (`triage_agent.py`)
- **Role**: First point of contact, routes to specialists
- **Model**: gpt-4o
- **Guardrails**: `real_estate_guardrail` (blocks off-topic messages)
- **Handoffs**: Aria, Booking, Legal, FAQ

### 2. Aria Agent (`aria_agent.py`)
- **Role**: Lead capture + property search
- **Model**: gpt-4o
- **Tools**: 
  - `save_lead` - Saves qualified leads to database
  - `search_properties` - Searches properties by budget/location
  - `get_property_detail` - Gets detailed property info
- **Dynamic Instructions**: Updates based on what info is already collected
- **Context Tracking**: Remembers name, phone, email, budget, location across conversation

### 3. Booking Agent (`booking_agent.py`)
- **Role**: Schedule property viewings
- **Model**: gpt-4o-mini (cheaper for simple task)
- **Tools**: `schedule_viewing`

### 4. Legal Agent (`legal_agent.py`)
- **Role**: Explains Pakistan real estate legal concepts
- **Model**: gpt-4o-mini
- **Topics**: NOC, title deed, stamp duty, registry, possession

### 5. FAQ Agent (`faq_agent.py`)
- **Role**: Answers company questions
- **Model**: gpt-4o-mini
- **Topics**: Office locations, commission, payment plans, services

## Session Management

### UserContext (`agent_definitions/context.py`)
Tracks conversation state across agent interactions:

```python
class UserContext(BaseModel):
    session_id: str
    page_referrer: str
    viewed_property_ids: List[int]
    
    # Collected by Aria
    collected_name: Optional[str]
    collected_phone: Optional[str]
    collected_email: Optional[str]
    budget: Optional[str]
    location: Optional[str]
    property_type: Optional[str]
    timeline: Optional[str]
    
    detected_mood: str = 'neutral'
```

### ChatSession Model (`models/chat_session.py`)
Persists context to PostgreSQL:
- `session_id` (primary key)
- `context_data` (JSON) - stores UserContext fields
- `created_at`, `updated_at` timestamps

## Chat Endpoint Integration

### `/api/chat` (`routers/chat.py`)

**Flow:**
1. Load or create session from database
2. Build UserContext from stored data + request
3. Run `triage_agent` with `Runner.run()`
4. Save updated context back to database
5. Return agent's response

**Request:**
```json
{
  "message": "I want to buy a house",
  "session_id": "uuid-here",
  "referrer": "/",
  "viewed_ids": [1, 2, 3]
}
```

**Response:**
```json
{
  "reply": "Assalam o Alaikum! Welcome to LuxeHomes Pakistan...",
  "session_id": "uuid-here",
  "lead_captured": false
}
```

## Guardrails

### Relevance Guardrail (`guardrails/relevance_guard.py`)
- **Purpose**: Blocks off-topic messages before they reach main agents
- **Model**: gpt-4o-mini (cheap, fast)
- **Blocks**: Homework help, recipes, programming, politics, medical advice
- **Allows**: Property buying/selling, real estate investment, legal questions, viewings

## Function Tools

### 1. `save_lead` (`tools/save_lead.py`)
Saves qualified lead after collecting name, phone, email.

**Actions:**
- Updates UserContext
- Calculates lead score
- Saves to database
- Sends WhatsApp notification to agent
- Sends email notification to admin

### 2. `search_properties` (`tools/search_properties.py`)
Searches properties by budget and location.

**Returns:** List of matching properties with basic info

### 3. `get_property_detail` (`tools/get_property_detail.py`)
Gets detailed information for a specific property.

**Returns:** Full property details including images, amenities, floor plans

### 4. `schedule_viewing` (`tools/schedule_viewing.py`)
Schedules a property viewing appointment.

**Actions:**
- Creates appointment in database
- Sends confirmation to user
- Notifies agent

## Setup

### 1. Install Dependencies
```bash
pip install agents  # OpenAI Agents SDK
```

### 2. Configure Environment
Add to `.env`:
```bash
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
OPENAI_MODEL=gpt-4o
```

### 3. Run Database Migration
```bash
alembic upgrade head
```

### 4. Start Server
```bash
uvicorn main:app --reload
```

## Testing

### Manual Test
```bash
python test_chat_integration.py
```

### cURL Test
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Hi, I want to buy a house",
    "session_id": "test-session-123"
  }'
```

### Expected Flow
1. **User**: "Hi, I want to buy a house"
   - **Triage**: Routes to Aria
   - **Aria**: Greets and asks about budget

2. **User**: "My budget is 2 crore"
   - **Aria**: Asks about preferred location

3. **User**: "DHA Phase 6 Karachi"
   - **Aria**: Searches properties, asks for name

4. **User**: "My name is Ahmed"
   - **Aria**: Asks for phone number

5. **User**: "0300-1234567"
   - **Aria**: Asks for email

6. **User**: "ahmed@example.com"
   - **Aria**: Calls `save_lead`, confirms capture
   - **Response**: `lead_captured: true`

## Cost Optimization

- **Triage**: gpt-4o (needs good routing)
- **Aria**: gpt-4o (complex lead capture logic)
- **Booking/Legal/FAQ**: gpt-4o-mini (simple, deterministic tasks)
- **Guardrail**: gpt-4o-mini (fast, cheap filtering)

## Monitoring

### Key Metrics
- Lead capture rate (% of sessions that capture name+phone+email)
- Average messages to capture
- Agent handoff accuracy
- Guardrail block rate
- Response latency

### Logs
All agent interactions are logged via FastAPI's logging system.

## Troubleshooting

### Import Error: "cannot import name 'Agent'"
**Cause**: Local `agents/` directory conflicts with OpenAI SDK
**Fix**: We renamed to `agent_definitions/` to avoid conflict

### "Tool name contains invalid characters"
**Cause**: Agent names with spaces (e.g., "Booking Agent")
**Fix**: SDK auto-transforms to snake_case (e.g., "transfer_to_booking_agent")
**Impact**: None - this is just a warning

### Session Not Persisting
**Check**: 
1. Database migration applied: `alembic upgrade head`
2. ChatSession model imported in `models/__init__.py`
3. Database connection working

### Agent Not Responding
**Check**:
1. OPENAI_API_KEY set in `.env`
2. API key has credits
3. Check logs for OpenAI API errors

## Next Steps

1. **Frontend Integration**: Connect Next.js chat UI to `/api/chat`
2. **Drip Campaign**: Implement follow-up message sequences
3. **Analytics Dashboard**: Track agent performance metrics
4. **A/B Testing**: Test different agent instructions
5. **Voice Integration**: Add OpenAI Realtime API for voice calls
