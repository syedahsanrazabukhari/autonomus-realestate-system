# LuxeHomes Pakistan - Implementation Tasks

**Version:** 1.0.0  
**Date:** 2026-05-07  
**Status:** Not Started  
**Based on:** plan.md v1.0.0

---

## Task Organization

Tasks are organized by phase and numbered sequentially. Each task includes:
- **ID:** Unique identifier
- **Title:** Brief description
- **Owner:** Backend (B), Agents (A), Frontend (F), or All
- **Status:** Not Started, In Progress, Blocked, Done
- **Dependencies:** Tasks that must be completed first
- **Acceptance Criteria:** How to verify completion
- **Estimated Time:** Hours or days

---

## Phase 1: Foundation (Week 1)

### P1-T1: UV Setup and Project Initialization
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** None  
**Estimated Time:** 2 hours

**Tasks:**
1. Create `luxehomes-backend` directory
2. Run `uv init`
3. Add core dependencies: `uv add fastapi uvicorn[standard] python-dotenv`
4. Add OpenAI SDK: `uv add openai-agents`
5. Add database: `uv add sqlalchemy asyncpg alembic`
6. Add auth: `uv add python-jose[cryptography] passlib[bcrypt]`
7. Add services: `uv add redis[hiredis] twilio resend`
8. Add dev dependencies: `uv add --dev pytest pytest-asyncio httpx ruff mypy`
9. Verify: `uv run python --version` shows Python 3.13.x

**Acceptance Criteria:**
- [ ] `pyproject.toml` exists with all dependencies
- [ ] `uv.lock` file generated
- [ ] `uv run python --version` works
- [ ] All dependencies install without errors

---

### P1-T2: Create Folder Structure
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** P1-T1  
**Estimated Time:** 1 hour

**Tasks:**
1. Create all folders from blueprint Section 03
2. Create `__init__.py` in all Python packages
3. Create `.gitignore` file
4. Create `.env.example` template

**Acceptance Criteria:**
- [ ] All folders exist: `models/`, `schemas/`, `routers/`, `agents/`, `tools/`, `guardrails/`, `services/`, `tests/`
- [ ] All `__init__.py` files created
- [ ] `.gitignore` includes `.env`, `__pycache__`, `.pytest_cache`, `uv.lock`

---

### P1-T3: Environment Configuration
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** P1-T2  
**Estimated Time:** 1 hour

**Tasks:**
1. Create `.env` file with all required variables
2. Create `config.py` with Pydantic Settings model
3. Test loading environment variables

**Acceptance Criteria:**
- [ ] `.env` file exists (not committed to git)
- [ ] `.env.example` exists (committed to git)
- [ ] `config.py` loads all settings correctly
- [ ] `uv run python -c 'from config import settings; print(settings.APP_NAME)'` works

---

### P1-T4: Database Setup
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** P1-T3  
**Estimated Time:** 2 hours

**Tasks:**
1. Create `database.py` with async engine and SessionLocal
2. Initialize Alembic: `uv run alembic init alembic`
3. Configure Alembic to use async engine
4. Test database connection

**Acceptance Criteria:**
- [ ] `database.py` exports `engine`, `AsyncSessionLocal`, `Base`, `get_db`
- [ ] Alembic initialized
- [ ] `alembic.ini` configured with DATABASE_URL
- [ ] Database connection test passes

---

### P1-T5: Create Lead Model
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** P1-T4  
**Estimated Time:** 1 hour

**Tasks:**
1. Create `models/lead.py` with all fields from blueprint
2. Include: id, name, email, phone, budget, location, property_type, timeline, source, status, score, notes, session_id, created_at, updated_at
3. Add indexes on status, score, created_at

**Acceptance Criteria:**
- [ ] `models/lead.py` exists with Lead class
- [ ] All fields defined with correct types
- [ ] Indexes added
- [ ] Timestamps (created_at, updated_at) included

---

### P1-T6: Create Property Model
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** P1-T4  
**Estimated Time:** 1 hour

**Tasks:**
1. Create `models/property.py` with all fields from blueprint
2. Include: id, title, description, price_crore, price_display, bedrooms, bathrooms, area_sqft, area_marla, city_area, city, property_type, purpose, status, is_featured, is_verified, images (JSON), amenities (JSON), latitude, longitude, created_at
3. Add indexes on city_area, price_crore, status

**Acceptance Criteria:**
- [ ] `models/property.py` exists with Property class
- [ ] All fields defined with correct types
- [ ] JSON fields for images and amenities
- [ ] Indexes added

---

### P1-T7: Create AdminUser Model
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** P1-T4  
**Estimated Time:** 30 minutes

**Tasks:**
1. Create `models/admin_user.py`
2. Include: id, email, hashed_password, name, role, is_active, last_login, created_at, updated_at
3. Add unique constraint on email

**Acceptance Criteria:**
- [ ] `models/admin_user.py` exists with AdminUser class
- [ ] Email is unique
- [ ] Password field is hashed_password (not plaintext)

---

### P1-T8: Create Appointment Model
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** P1-T4  
**Estimated Time:** 30 minutes

**Tasks:**
1. Create `models/appointment.py`
2. Include: id, lead_name, lead_phone, property_title, preferred_date, status, created_at

**Acceptance Criteria:**
- [ ] `models/appointment.py` exists with Appointment class
- [ ] All fields defined

---

### P1-T9: Generate and Run Initial Migration
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** P1-T5, P1-T6, P1-T7, P1-T8  
**Estimated Time:** 1 hour

**Tasks:**
1. Import all models in `models/__init__.py`
2. Run: `uv run alembic revision --autogenerate -m "initial_tables"`
3. Review generated migration
4. Run: `uv run alembic upgrade head`
5. Verify tables created in database

**Acceptance Criteria:**
- [ ] Migration file generated in `alembic/versions/`
- [ ] Migration reviewed and looks correct
- [ ] `uv run alembic upgrade head` succeeds
- [ ] All 4 tables exist in database (leads, properties, admin_users, appointments)

---

### P1-T10: Create FastAPI Main App
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** P1-T9  
**Estimated Time:** 1 hour

**Tasks:**
1. Create `main.py` with FastAPI app
2. Add CORS middleware
3. Add lifespan context manager for database
4. Create health check endpoint: `GET /health`
5. Test server starts: `uv run uvicorn main:app --reload`

**Acceptance Criteria:**
- [ ] `main.py` exists with FastAPI app
- [ ] CORS configured for frontend URL
- [ ] Health check endpoint returns 200
- [ ] Server starts without errors
- [ ] Can access `http://localhost:8000/health`

---

### P1-T11: Create Property Schemas
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** P1-T6  
**Estimated Time:** 1 hour

**Tasks:**
1. Create `schemas/property.py`
2. Define PropertyOut schema (for responses)
3. Add validation and examples

**Acceptance Criteria:**
- [ ] `schemas/property.py` exists
- [ ] PropertyOut schema matches Property model
- [ ] `from_attributes = True` configured

---

### P1-T12: Create Properties Router
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** P1-T10, P1-T11  
**Estimated Time:** 2 hours

**Tasks:**
1. Create `routers/properties.py`
2. Implement `GET /api/properties` with pagination and filters
3. Implement `GET /api/properties/{id}`
4. Register router in `main.py`
5. Test endpoints with sample data

**Acceptance Criteria:**
- [ ] `routers/properties.py` exists
- [ ] `GET /api/properties` returns list with pagination
- [ ] `GET /api/properties/{id}` returns single property
- [ ] 404 returned for non-existent property
- [ ] Router registered in main.py
- [ ] Endpoints accessible at `/api/properties`

---

### P1-T13: Seed Sample Properties
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** P1-T12  
**Estimated Time:** 1 hour

**Tasks:**
1. Create script to seed 10 sample properties
2. Include variety: apartments, houses, villas in different areas
3. Run seed script

**Acceptance Criteria:**
- [ ] Seed script exists
- [ ] 10 properties in database
- [ ] Properties have realistic data (prices, locations, etc.)
- [ ] `GET /api/properties` returns seeded properties

---

### P1-T14: Write Basic Tests
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** P1-T12  
**Estimated Time:** 2 hours

**Tasks:**
1. Create `tests/conftest.py` with fixtures
2. Create `tests/test_properties.py`
3. Test GET /api/properties
4. Test GET /api/properties/{id}
5. Test 404 for non-existent property

**Acceptance Criteria:**
- [ ] Test fixtures created (client, db)
- [ ] All property endpoint tests pass
- [ ] `uv run pytest` succeeds

---

## Phase 2: Lead Capture Flow (Week 2-3)

### P2-T1: Create UserContext Model
**Owner:** Agents  
**Status:** Not Started  
**Dependencies:** P1-T14  
**Estimated Time:** 1 hour

**Tasks:**
1. Create `agents/context.py`
2. Define UserContext Pydantic model
3. Include: session_id, page_referrer, viewed_property_ids, collected_name, collected_phone, collected_email, budget, location, property_type, timeline, detected_mood

**Acceptance Criteria:**
- [ ] `agents/context.py` exists
- [ ] UserContext model defined with all fields
- [ ] Optional fields properly typed

---

### P2-T2: Create save_lead Function Tool
**Owner:** Agents  
**Status:** Not Started  
**Dependencies:** P2-T1  
**Estimated Time:** 2 hours

**Tasks:**
1. Create `tools/save_lead.py`
2. Implement @function_tool decorator
3. Save lead to database
4. Update UserContext
5. Calculate lead score
6. Trigger notifications (fire-and-forget)
7. Return confirmation message

**Acceptance Criteria:**
- [ ] `tools/save_lead.py` exists
- [ ] Function has proper docstring (required by SDK)
- [ ] Lead saved to database
- [ ] Context updated
- [ ] Score calculated
- [ ] Returns user-friendly message

---

### P2-T3: Create search_properties Function Tool
**Owner:** Agents  
**Status:** Not Started  
**Dependencies:** P1-T12  
**Estimated Time:** 2 hours

**Tasks:**
1. Create `tools/search_properties.py`
2. Implement @function_tool decorator
3. Query database with filters (location, budget, bedrooms, property_type)
4. Return max 3 properties
5. Format results conversationally

**Acceptance Criteria:**
- [ ] `tools/search_properties.py` exists
- [ ] Function has proper docstring
- [ ] Queries database correctly
- [ ] Returns max 3 results
- [ ] Handles "no results" gracefully

---

### P2-T4: Create get_property_detail Function Tool
**Owner:** Agents  
**Status:** Not Started  
**Dependencies:** P1-T12  
**Estimated Time:** 1 hour

**Tasks:**
1. Create `tools/get_property_detail.py`
2. Implement @function_tool decorator
3. Get single property by ID
4. Return detailed information

**Acceptance Criteria:**
- [ ] `tools/get_property_detail.py` exists
- [ ] Function has proper docstring
- [ ] Returns property details
- [ ] Handles non-existent property

---

### P2-T5: Implement Lead Scoring Algorithm
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** None  
**Estimated Time:** 2 hours

**Tasks:**
1. Create `services/lead_scorer.py`
2. Implement calculate_score(budget, timeline, viewed_ids) function
3. Implement score_label(score) function
4. Test with various inputs

**Acceptance Criteria:**
- [ ] `services/lead_scorer.py` exists
- [ ] calculate_score returns 0-100
- [ ] score_label returns HOT/WARM/COLD with action
- [ ] Algorithm matches blueprint logic

---

### P2-T6: Implement WhatsApp Notification
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** P2-T5  
**Estimated Time:** 2 hours

**Tasks:**
1. Create `services/notifications.py`
2. Implement notify_agent_whatsapp function
3. Use Twilio API
4. Respect DRY_RUN mode
5. Test with real phone number

**Acceptance Criteria:**
- [ ] `services/notifications.py` exists
- [ ] WhatsApp notification sent via Twilio
- [ ] DRY_RUN mode logs instead of sending
- [ ] Message includes name, phone, budget, location, score
- [ ] Test notification received

---

### P2-T7: Implement Email Notification
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** P2-T5  
**Estimated Time:** 2 hours

**Tasks:**
1. Add notify_admin_email function to `services/notifications.py`
2. Create HTML email template
3. Use Resend API
4. Respect DRY_RUN mode
5. Test with real email

**Acceptance Criteria:**
- [ ] Email notification sent via Resend
- [ ] HTML template looks good
- [ ] DRY_RUN mode logs instead of sending
- [ ] Email includes all lead details
- [ ] Test email received

---

### P2-T8: Create Relevance Guardrail
**Owner:** Agents  
**Status:** Not Started  
**Dependencies:** None  
**Estimated Time:** 2 hours

**Tasks:**
1. Create `guardrails/relevance_guard.py`
2. Implement relevance checker agent (gpt-4o-mini)
3. Implement @input_guardrail decorator
4. Test with on-topic and off-topic messages

**Acceptance Criteria:**
- [ ] `guardrails/relevance_guard.py` exists
- [ ] Relevance checker uses gpt-4o-mini
- [ ] Blocks off-topic messages
- [ ] Allows real estate messages
- [ ] Test cases pass

---

### P2-T9: Create Triage Agent
**Owner:** Agents  
**Status:** Not Started  
**Dependencies:** P2-T8  
**Estimated Time:** 2 hours

**Tasks:**
1. Create `agents/triage_agent.py`
2. Define agent with instructions
3. Configure handoffs to all specialist agents
4. Attach relevance guardrail
5. Test routing to different agents

**Acceptance Criteria:**
- [ ] `agents/triage_agent.py` exists
- [ ] Agent greets warmly
- [ ] Routes to correct specialist based on intent
- [ ] Guardrail attached
- [ ] Test routing works

---

### P2-T10: Create Aria Agent
**Owner:** Agents  
**Status:** Not Started  
**Dependencies:** P2-T1, P2-T2, P2-T3, P2-T4  
**Estimated Time:** 3 hours

**Tasks:**
1. Create `agents/aria_agent.py`
2. Implement dynamic instructions function
3. Configure tools: save_lead, search_properties, get_property_detail
4. Test lead capture flow
5. Test bilingual support (Urdu + English)

**Acceptance Criteria:**
- [ ] `agents/aria_agent.py` exists
- [ ] Dynamic instructions update based on context
- [ ] Collects info one piece at a time
- [ ] Calls save_lead when name + phone + email collected
- [ ] Responds in Urdu when user writes in Urdu
- [ ] Test conversations complete successfully

---

### P2-T11: Create Chat Schemas
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** None  
**Estimated Time:** 1 hour

**Tasks:**
1. Create `schemas/chat.py`
2. Define ChatRequest schema
3. Define ChatResponse schema

**Acceptance Criteria:**
- [ ] `schemas/chat.py` exists
- [ ] ChatRequest includes message, session_id, referrer, viewed_ids
- [ ] ChatResponse includes reply, session_id, lead_captured

---

### P2-T12: Create Chat Router
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** P2-T9, P2-T10, P2-T11  
**Estimated Time:** 3 hours

**Tasks:**
1. Create `routers/chat.py`
2. Implement POST /api/chat endpoint
3. Integrate with triage_agent using Runner.run()
4. Handle InputGuardrailTripwireTriggered exception
5. Register router in main.py
6. Test endpoint

**Acceptance Criteria:**
- [ ] `routers/chat.py` exists
- [ ] POST /api/chat works
- [ ] Integrates with agents correctly
- [ ] Guardrail exceptions handled
- [ ] Session persistence works
- [ ] Router registered in main.py

---

### P2-T13: End-to-End Lead Capture Test
**Owner:** All  
**Status:** Not Started  
**Dependencies:** P2-T12  
**Estimated Time:** 3 hours

**Tasks:**
1. Create `tests/test_lead_capture.py`
2. Test full conversation flow
3. Verify lead saved to database
4. Verify notifications sent (DRY_RUN)
5. Verify score calculated correctly

**Acceptance Criteria:**
- [ ] Test simulates full conversation
- [ ] Lead saved with all fields
- [ ] Score calculated correctly
- [ ] Notifications logged (DRY_RUN)
- [ ] Test passes consistently

---

## Phase 3: Additional Agents (Week 3-4)

### P3-T1: Create Property Agent
**Owner:** Agents  
**Status:** Not Started  
**Dependencies:** P2-T3, P2-T4  
**Estimated Time:** 2 hours

**Acceptance Criteria:**
- [ ] Property agent created
- [ ] Uses search_properties and get_property_detail tools
- [ ] Returns max 3 properties
- [ ] Handoff configured in triage

---

### P3-T2: Create Booking Agent
**Owner:** Agents  
**Status:** Not Started  
**Dependencies:** None  
**Estimated Time:** 2 hours

**Acceptance Criteria:**
- [ ] Booking agent created
- [ ] Uses schedule_viewing tool (needs_approval=True)
- [ ] Confirms details before scheduling
- [ ] Handoff configured in triage

---

### P3-T3: Create schedule_viewing Function Tool
**Owner:** Agents  
**Status:** Not Started  
**Dependencies:** None  
**Estimated Time:** 2 hours

**Acceptance Criteria:**
- [ ] schedule_viewing tool created
- [ ] needs_approval=True set
- [ ] Saves to appointments table
- [ ] Returns confirmation message

---

### P3-T4: Create Legal Agent
**Owner:** Agents  
**Status:** Not Started  
**Dependencies:** None  
**Estimated Time:** 1 hour

**Acceptance Criteria:**
- [ ] Legal agent created
- [ ] Explains NOC, title deed, stamp duty, CVT, mutation
- [ ] No tools needed (knowledge-based)
- [ ] Handoff configured in triage

---

### P3-T5: Create FAQ Agent
**Owner:** Agents  
**Status:** Not Started  
**Dependencies:** None  
**Estimated Time:** 1 hour

**Acceptance Criteria:**
- [ ] FAQ agent created
- [ ] Answers agency questions (locations, commission, payment plans)
- [ ] No tools needed (knowledge-based)
- [ ] Handoff configured in triage

---

### P3-T6: Test Agent Handoffs
**Owner:** Agents  
**Status:** Not Started  
**Dependencies:** P3-T1, P3-T2, P3-T4, P3-T5  
**Estimated Time:** 2 hours

**Acceptance Criteria:**
- [ ] Test triage → aria handoff
- [ ] Test triage → property handoff
- [ ] Test triage → booking handoff
- [ ] Test triage → legal handoff
- [ ] Test triage → faq handoff
- [ ] All handoffs work smoothly

---

## Phase 4: Admin Dashboard (Week 4-5)

### P4-T1: Create Auth Service
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** P1-T7  
**Estimated Time:** 3 hours

**Tasks:**
1. Create `services/auth.py`
2. Implement password hashing (bcrypt)
3. Implement JWT token creation
4. Implement get_current_admin dependency
5. Test authentication flow

**Acceptance Criteria:**
- [ ] Password hashing works
- [ ] JWT tokens generated correctly
- [ ] get_current_admin validates tokens
- [ ] Expired tokens rejected

---

### P4-T2: Create Auth Schemas
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** None  
**Estimated Time:** 1 hour

**Acceptance Criteria:**
- [ ] LoginRequest, LoginResponse schemas created
- [ ] RegisterRequest schema created
- [ ] ChangePasswordRequest schema created

---

### P4-T3: Create Auth Router
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** P4-T1, P4-T2  
**Estimated Time:** 3 hours

**Tasks:**
1. Create `routers/auth.py`
2. Implement POST /api/auth/login
3. Implement POST /api/auth/register
4. Implement GET /api/auth/me
5. Implement POST /api/auth/change-password
6. Register router in main.py

**Acceptance Criteria:**
- [ ] All auth endpoints work
- [ ] Login returns JWT token
- [ ] Protected endpoints require token
- [ ] Invalid tokens rejected

---

### P4-T4: Create Lead Schemas
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** P1-T5  
**Estimated Time:** 1 hour

**Acceptance Criteria:**
- [ ] LeadOut schema created
- [ ] LeadUpdate schema created
- [ ] Schemas match Lead model

---

### P4-T5: Create Admin Router
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** P4-T1, P4-T4  
**Estimated Time:** 4 hours

**Tasks:**
1. Create `routers/admin.py`
2. Implement GET /api/admin/leads (with filters)
3. Implement PATCH /api/admin/leads/{id}
4. Implement GET /api/admin/analytics
5. Implement POST /api/admin/leads/{id}/approve (for viewings)
6. All endpoints protected with get_current_admin
7. Register router in main.py

**Acceptance Criteria:**
- [ ] All admin endpoints work
- [ ] Require JWT authentication
- [ ] Filters work (status, score, date)
- [ ] Analytics returns correct data

---

### P4-T6: Test Admin Endpoints
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** P4-T5  
**Estimated Time:** 2 hours

**Acceptance Criteria:**
- [ ] Test login flow
- [ ] Test protected endpoints with/without token
- [ ] Test lead filtering
- [ ] Test lead updates
- [ ] All tests pass

---

## Phase 5: Voice AI (Week 5-6)

### P5-T1: Create Voice Agent
**Owner:** Agents  
**Status:** Not Started  
**Dependencies:** P2-T10  
**Estimated Time:** 3 hours

**Acceptance Criteria:**
- [ ] Voice agent created using RealtimeAgent
- [ ] Max 2 sentences per response
- [ ] No markdown in responses
- [ ] Bilingual support (Urdu + English)
- [ ] Uses save_lead and search_properties tools

---

### P5-T2: Create Voice Router
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** P5-T1  
**Estimated Time:** 4 hours

**Tasks:**
1. Create `routers/voice.py`
2. Implement WebSocket endpoint: WS /ws/voice/{session_id}
3. Set up RealtimeRunner
4. Handle audio streaming (browser → backend → OpenAI)
5. Handle events (audio_delta, tool_call_completed)
6. Register router in main.py

**Acceptance Criteria:**
- [ ] WebSocket endpoint works
- [ ] Audio streams bidirectionally
- [ ] Voice agent responds
- [ ] Tool calls work in voice mode
- [ ] WebSocket latency < 500ms

---

### P5-T3: Test Voice AI
**Owner:** Agents + Backend  
**Status:** Not Started  
**Dependencies:** P5-T2  
**Estimated Time:** 3 hours

**Acceptance Criteria:**
- [ ] Voice chat works end-to-end
- [ ] Bilingual voice support verified
- [ ] Lead capture works via voice
- [ ] Audio quality acceptable
- [ ] No significant latency

---

## Phase 6: Frontend (Week 6-8)

**Note:** Frontend tasks are Friend 2's responsibility. Backend must provide working APIs first.

### P6-T1: Next.js Project Setup
**Owner:** Frontend  
**Status:** Not Started  
**Dependencies:** P2-T12, P4-T5  
**Estimated Time:** 2 hours

---

### P6-T2: Chat Widget Component
**Owner:** Frontend  
**Status:** Not Started  
**Dependencies:** P6-T1  
**Estimated Time:** 6 hours

---

### P6-T3: Voice Widget Component
**Owner:** Frontend  
**Status:** Not Started  
**Dependencies:** P5-T2  
**Estimated Time:** 6 hours

---

### P6-T4: Property Pages
**Owner:** Frontend  
**Status:** Not Started  
**Dependencies:** P1-T12  
**Estimated Time:** 8 hours

---

### P6-T5: Admin Dashboard
**Owner:** Frontend  
**Status:** Not Started  
**Dependencies:** P4-T5  
**Estimated Time:** 12 hours

---

## Phase 7: Enhancements (Week 8-10)

### P7-T1: Implement Drip Campaign Scheduler
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** P2-T6  
**Estimated Time:** 6 hours

---

### P7-T2: Create Drip Message Templates
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** P7-T1  
**Estimated Time:** 3 hours

---

### P7-T3: Implement Output Safety Guardrail
**Owner:** Agents  
**Status:** Not Started  
**Dependencies:** None  
**Estimated Time:** 3 hours

---

### P7-T4: Performance Optimization
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** All previous phases  
**Estimated Time:** 8 hours

---

### P7-T5: Security Review
**Owner:** All  
**Status:** Not Started  
**Dependencies:** All previous phases  
**Estimated Time:** 4 hours

---

## Phase 8: Deployment (Week 10-12)

### P8-T1: Set Up Railway Backend
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** All previous phases  
**Estimated Time:** 4 hours

---

### P8-T2: Set Up Vercel Frontend
**Owner:** Frontend  
**Status:** Not Started  
**Dependencies:** P6 complete  
**Estimated Time:** 2 hours

---

### P8-T3: Production Database Setup
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** P8-T1  
**Estimated Time:** 2 hours

---

### P8-T4: Run Production Migrations
**Owner:** Backend  
**Status:** Not Started  
**Dependencies:** P8-T3  
**Estimated Time:** 1 hour

---

### P8-T5: Configure Domain and SSL
**Owner:** Backend + Frontend  
**Status:** Not Started  
**Dependencies:** P8-T1, P8-T2  
**Estimated Time:** 2 hours

---

### P8-T6: Production Smoke Test
**Owner:** All  
**Status:** Not Started  
**Dependencies:** P8-T5  
**Estimated Time:** 2 hours

---

## Task Summary

**Total Tasks:** 70+  
**Backend Tasks:** ~40  
**Agents Tasks:** ~20  
**Frontend Tasks:** ~10  

**Critical Path:**
P1 (Foundation) → P2 (Lead Capture) → P4 (Admin) → P6 (Frontend) → P8 (Deployment)

**Parallel Work:**
- P3 (Additional Agents) can be done in parallel with P4 (Admin)
- P5 (Voice AI) can be done in parallel with P6 (Frontend)

---

**Next Steps:**
1. Review and approve tasks
2. Assign tasks to team members
3. Set up task tracking (GitHub Issues, Trello, etc.)
4. Begin Phase 1 implementation
