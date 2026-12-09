# LuxeHomes Pakistan - Implementation Plan

**Version:** 1.0.0  
**Date:** 2026-05-07  
**Status:** Planning  
**Based on:** spec.md v1.0.0

---

## Implementation Strategy

### Approach: Incremental Development with Vertical Slices

We'll build the system in vertical slices, where each slice delivers end-to-end functionality:

**Slice 1:** Foundation (Database + Basic Endpoints)  
**Slice 2:** Lead Capture Flow (Core Revenue Feature)  
**Slice 3:** Property Search  
**Slice 4:** Admin Dashboard  
**Slice 5:** Voice AI  
**Slice 6:** Enhancements (Drip Campaign, Analytics)

Each slice is fully tested and deployable before moving to the next.

---

## Architecture Overview

### System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                         Frontend                             │
│  Next.js 14 + TypeScript + Tailwind + Radix UI              │
│  - Chat Widget (Text)                                        │
│  - Voice Widget (WebSocket)                                  │
│  - Admin Dashboard (JWT Protected)                           │
└────────────┬────────────────────────────────┬───────────────┘
             │ REST API                       │ WebSocket
             │ (JSON)                         │ (Audio/JSON)
┌────────────▼────────────────────────────────▼───────────────┐
│                    FastAPI Backend                           │
│  - Routers (chat, voice, properties, leads, admin, auth)    │
│  - Pydantic Schemas (validation)                             │
│  - JWT Authentication                                         │
│  - CORS Middleware                                            │
└────────────┬────────────────────────────────┬───────────────┘
             │                                 │
             │ Runner.run()                    │ Database Queries
             │                                 │
┌────────────▼───────────────┐   ┌────────────▼───────────────┐
│   OpenAI Agents SDK        │   │   PostgreSQL Database       │
│  - Triage Agent            │   │  - leads table              │
│  - Aria Agent              │   │  - properties table         │
│  - Property Agent          │   │  - appointments table       │
│  - Booking Agent           │   │  - admin_users table        │
│  - Legal Agent             │   │  - agent_sessions table     │
│  - FAQ Agent               │   │                             │
│  - Voice Agent             │   └─────────────────────────────┘
│                            │
│  Function Tools:           │   ┌─────────────────────────────┐
│  - save_lead               │   │   External Services         │
│  - search_properties       │   │  - OpenAI API (gpt-4o)      │
│  - schedule_viewing        │   │  - Twilio (WhatsApp)        │
│  - get_property_detail     │   │  - Resend (Email)           │
│                            │   │  - Redis (Cache/Sessions)   │
│  Guardrails:               │   └─────────────────────────────┘
│  - Input (relevance)       │
│  - Output (safety)         │
└────────────────────────────┘
```

### Key Architectural Decisions

**Decision 1: Multi-Agent Architecture**
- **Rationale:** Separation of concerns, easier testing, specialized agents
- **Trade-off:** More complex than single agent, but more maintainable
- **Alternative Considered:** Single agent with all capabilities (rejected: too complex)

**Decision 2: Function Tools as Database Bridge**
- **Rationale:** LLM never touches database directly, prevents hallucination
- **Trade-off:** Extra layer of abstraction, but ensures data integrity
- **Alternative Considered:** Direct database access (rejected: security risk)

**Decision 3: FastAPI + Async**
- **Rationale:** Modern, fast, async-first, great docs, type hints
- **Trade-off:** Requires async/await everywhere, but better performance
- **Alternative Considered:** Flask (rejected: not async), Django (rejected: too heavy)

**Decision 4: OpenAI Agents SDK**
- **Rationale:** Official SDK, handles handoffs, memory, guardrails
- **Trade-off:** Vendor lock-in, but best-in-class agent framework
- **Alternative Considered:** LangChain (rejected: too complex), Custom (rejected: reinventing wheel)

**Decision 5: PostgreSQL + SQLAlchemy**
- **Rationale:** Robust, ACID compliant, great ORM, async support
- **Trade-off:** More setup than SQLite, but production-ready
- **Alternative Considered:** MongoDB (rejected: need ACID), SQLite (rejected: not scalable)

**Decision 6: uv Package Manager**
- **Rationale:** Fast, modern, replaces pip + venv, lockfile support
- **Trade-off:** Newer tool, but much faster than pip
- **Alternative Considered:** pip + venv (rejected: slow), poetry (rejected: complex)

---

## Implementation Phases

### Phase 1: Foundation (Week 1)

**Goal:** Set up project structure, database, basic endpoints

**Tasks:**
1. UV setup + folder structure
2. Environment configuration (.env, config.py)
3. Database models (Lead, Property, AdminUser, Appointment)
4. Alembic migrations
5. FastAPI main app + health check
6. Properties endpoint (GET /api/properties, GET /api/properties/{id})
7. Basic tests

**Deliverables:**
- ✅ Project structure created
- ✅ Database tables created
- ✅ Properties endpoint working
- ✅ Health check endpoint working
- ✅ Tests passing

**Dependencies:** None

**Risks:** None (straightforward setup)

---

### Phase 2: Lead Capture Flow (Week 2-3)

**Goal:** Core revenue feature - autonomous lead capture

**Tasks:**
1. Create UserContext model
2. Implement Triage Agent
3. Implement Aria Agent (lead capture)
4. Implement save_lead function tool
5. Implement search_properties function tool
6. Implement input guardrail (relevance check)
7. Create chat endpoint (POST /api/chat)
8. Implement lead scoring algorithm
9. Implement WhatsApp notification (Twilio)
10. Implement email notification (Resend)
11. End-to-end testing of lead capture flow

**Deliverables:**
- ✅ Chat endpoint working
- ✅ Aria collects name, phone, email, budget, location
- ✅ Leads saved to database with scores
- ✅ WhatsApp notification sent to agent
- ✅ Email notification sent to admin
- ✅ Property search returns results
- ✅ End-to-end test passes

**Dependencies:** Phase 1 complete

**Risks:**
- OpenAI API rate limits (mitigation: implement retry logic)
- Twilio/Resend setup issues (mitigation: use DRY_RUN mode during dev)

---

### Phase 3: Additional Agents (Week 3-4)

**Goal:** Complete multi-agent system

**Tasks:**
1. Implement Property Agent
2. Implement Booking Agent
3. Implement Legal Agent
4. Implement FAQ Agent
5. Implement schedule_viewing function tool (HITL)
6. Test agent handoffs
7. Test bilingual support (Urdu + English)

**Deliverables:**
- ✅ All 6 agents working
- ✅ Handoffs working correctly
- ✅ Bilingual support verified
- ✅ Viewing requests captured

**Dependencies:** Phase 2 complete

**Risks:**
- Agent handoff complexity (mitigation: thorough testing)

---

### Phase 4: Admin Dashboard (Week 4-5)

**Goal:** Admin can view and manage leads

**Tasks:**
1. Create AdminUser model
2. Implement JWT authentication
3. Create auth endpoints (login, register, me, change-password)
4. Create admin endpoints (leads, analytics, approve-viewing)
5. Implement get_current_admin dependency
6. Test authentication flow
7. Test admin endpoints

**Deliverables:**
- ✅ Admin can login
- ✅ Admin can view all leads
- ✅ Admin can update lead status
- ✅ Admin can approve viewing requests
- ✅ Admin can view analytics

**Dependencies:** Phase 2 complete

**Risks:**
- JWT security (mitigation: follow best practices, 60-min expiration)

---

### Phase 5: Voice AI (Week 5-6)

**Goal:** Real-time voice chatbot

**Tasks:**
1. Implement Voice Agent (RealtimeAgent)
2. Create voice WebSocket endpoint
3. Implement audio streaming (browser → backend → OpenAI)
4. Test bilingual voice support
5. Test voice lead capture

**Deliverables:**
- ✅ Voice chat working
- ✅ Bilingual voice support (Urdu + English)
- ✅ Voice lead capture working
- ✅ WebSocket latency < 500ms

**Dependencies:** Phase 2 complete

**Risks:**
- WebSocket complexity (mitigation: use OpenAI SDK examples)
- Audio format issues (mitigation: use PCM16 as specified)

---

### Phase 6: Frontend (Week 6-8)

**Goal:** User-facing web interface

**Tasks:**
1. Next.js project setup
2. Chat widget component
3. Voice widget component
4. Property listing page
5. Property detail page
6. Admin dashboard (Kanban board)
7. Admin analytics page
8. Authentication flow
9. Mobile responsive design

**Deliverables:**
- ✅ Chat widget working
- ✅ Voice widget working
- ✅ Property pages working
- ✅ Admin dashboard working
- ✅ Mobile responsive

**Dependencies:** Phases 2, 4, 5 complete

**Risks:**
- Frontend-backend integration (mitigation: clear API contracts)

**Note:** Frontend is Friend 2's responsibility, but backend must provide working APIs first.

---

### Phase 7: Enhancements (Week 8-10)

**Goal:** WhatsApp drip campaign and optimizations

**Tasks:**
1. Implement drip campaign scheduler
2. Create drip message templates
3. Implement opt-out handling
4. Add output guardrail (safety check)
5. Performance optimization (indexes, caching)
6. Security review
7. Load testing

**Deliverables:**
- ✅ Drip campaign active
- ✅ Opt-out working
- ✅ Response time < 3s (p95)
- ✅ Security review passed
- ✅ Load test passed (100 concurrent users)

**Dependencies:** All previous phases complete

**Risks:**
- Drip campaign complexity (mitigation: start simple, iterate)

---

### Phase 8: Deployment (Week 10-12)

**Goal:** Production deployment

**Tasks:**
1. Set up Railway (backend)
2. Set up Vercel (frontend)
3. Configure production environment variables
4. Set up PostgreSQL and Redis on Railway
5. Run database migrations on production
6. Configure domain and SSL
7. Set up monitoring and alerts
8. Create runbooks for common issues
9. Train sales team on using the system

**Deliverables:**
- ✅ Backend deployed to Railway
- ✅ Frontend deployed to Vercel
- ✅ Production database configured
- ✅ Domain configured with SSL
- ✅ Monitoring active
- ✅ Team trained

**Dependencies:** All previous phases complete

**Risks:**
- Deployment issues (mitigation: test on staging first)
- Production bugs (mitigation: comprehensive testing)

---

## Technical Implementation Details

### Backend Structure

```
luxehomes-backend/
├── main.py                 # FastAPI app, CORS, lifespan, router registration
├── config.py               # Pydantic settings from .env
├── database.py             # Async engine, SessionLocal, Base, get_db
├── .env                    # Secrets (never commit)
├── .env.example            # Template (commit this)
├── pyproject.toml          # uv project config
├── uv.lock                 # Lockfile (commit this)
│
├── models/                 # SQLAlchemy models
│   ├── __init__.py
│   ├── lead.py
│   ├── property.py
│   ├── appointment.py
│   └── admin_user.py
│
├── schemas/                # Pydantic schemas (request/response)
│   ├── __init__.py
│   ├── chat.py
│   ├── lead.py
│   ├── property.py
│   └── auth.py
│
├── routers/                # FastAPI routers
│   ├── __init__.py
│   ├── chat.py             # POST /api/chat
│   ├── voice.py            # WS /ws/voice/{session_id}
│   ├── properties.py       # GET /api/properties
│   ├── leads.py            # GET/POST /api/leads
│   ├── admin.py            # GET /api/admin/* (JWT protected)
│   └── auth.py             # POST /api/auth/login
│
├── agents/                 # OpenAI Agents SDK agents
│   ├── __init__.py
│   ├── context.py          # UserContext Pydantic model
│   ├── triage_agent.py
│   ├── aria_agent.py
│   ├── property_agent.py
│   ├── booking_agent.py
│   ├── legal_agent.py
│   ├── faq_agent.py
│   └── voice_agent.py
│
├── tools/                  # Function tools
│   ├── __init__.py
│   ├── save_lead.py
│   ├── search_properties.py
│   ├── schedule_viewing.py
│   └── get_property_detail.py
│
├── guardrails/             # Input/output guardrails
│   ├── __init__.py
│   ├── relevance_guard.py
│   └── output_safety_guard.py
│
├── services/               # Business logic
│   ├── __init__.py
│   ├── auth.py             # JWT, password hashing, get_current_admin
│   ├── notifications.py    # WhatsApp, email
│   ├── lead_scorer.py      # Score calculation
│   └── drip_scheduler.py   # Drip campaign
│
├── alembic/                # Database migrations
│   ├── versions/
│   └── env.py
│
└── tests/                  # Tests
    ├── __init__.py
    ├── test_lead_capture.py
    ├── test_agents.py
    ├── test_endpoints.py
    └── conftest.py
```

### Frontend Structure

```
luxehomes-frontend/
└── src/
    ├── app/
    │   ├── layout.tsx
    │   ├── page.tsx
    │   ├── properties/
    │   │   ├── page.tsx
    │   │   └── [id]/page.tsx
    │   └── admin/
    │       ├── layout.tsx
    │       ├── page.tsx
    │       ├── leads/page.tsx
    │       └── analytics/page.tsx
    │
    ├── components/
    │   ├── ui/
    │   ├── layout/
    │   ├── property/
    │   ├── chatbot/
    │   │   ├── ChatWidget.tsx
    │   │   ├── VoiceWidget.tsx
    │   │   └── ChatMessage.tsx
    │   └── admin/
    │       ├── LeadKanban.tsx
    │       └── LeadCard.tsx
    │
    ├── lib/
    │   ├── api.ts
    │   └── auth.ts
    │
    └── types/
        ├── property.ts
        └── lead.ts
```

---

## Database Schema Design

See `data-model.md` for detailed schema.

**Key Tables:**
- `leads` - Captured leads with scores
- `properties` - Property listings
- `appointments` - Viewing requests
- `admin_users` - Admin authentication
- `agent_sessions` - Conversation persistence (managed by OpenAI SDK)

**Key Indexes:**
- `leads.status` - Filtered often in dashboard
- `leads.score` - Sorted often for prioritization
- `leads.created_at` - Sorted for recent leads
- `properties.city_area` - Searched often
- `properties.price_crore` - Filtered often

---

## API Design

See `contracts/` folder for detailed API contracts.

**Key Endpoints:**

**Public:**
- `POST /api/chat` - Chat with Aria
- `WS /ws/voice/{session_id}` - Voice chat
- `GET /api/properties` - List properties
- `GET /api/properties/{id}` - Get property details

**Admin (JWT Protected):**
- `POST /api/auth/login` - Admin login
- `GET /api/auth/me` - Get current admin
- `GET /api/admin/leads` - List all leads
- `PATCH /api/admin/leads/{id}` - Update lead
- `GET /api/admin/analytics` - Dashboard stats
- `POST /api/admin/leads/{id}/approve` - Approve viewing

---

## Testing Strategy

### Unit Tests
- Function tools (save_lead, search_properties)
- Lead scoring algorithm
- Pydantic schema validation
- Database models

### Integration Tests
- Lead capture flow (end-to-end)
- Agent handoffs
- Property search
- Authentication flow
- Notification delivery

### Manual Tests
- Bilingual support (Urdu + English)
- Voice AI
- Admin dashboard
- Mobile responsiveness

### Performance Tests
- Load test: 100 concurrent chat sessions
- Response time: < 3s (p95)
- Database query time: < 100ms (p95)

---

## Deployment Strategy

### Environments

**Development:**
- Local machine
- DRY_RUN=true for notifications
- SQLite or local PostgreSQL
- No SSL

**Staging:**
- Railway (backend) + Vercel (frontend)
- Real PostgreSQL and Redis
- Real notifications (test phone/email)
- SSL enabled
- Test with production-like data

**Production:**
- Railway (backend) + Vercel (frontend)
- Production PostgreSQL and Redis
- Real notifications
- SSL enabled
- Monitoring and alerts active

### Deployment Process

1. **Code Review:** PR approved by team member
2. **Tests:** All tests pass on CI/CD
3. **Staging Deploy:** Deploy to staging, test manually
4. **Database Migration:** Run migrations on production
5. **Production Deploy:** Deploy backend, then frontend
6. **Smoke Test:** Test critical paths (lead capture, login)
7. **Monitor:** Watch logs and metrics for 1 hour

### Rollback Plan

If production deployment fails:
1. Revert backend deployment on Railway
2. Revert frontend deployment on Vercel
3. Rollback database migration if needed
4. Investigate issue on staging
5. Fix and redeploy

---

## Monitoring & Observability

### Metrics to Track

**Application Metrics:**
- Lead capture success rate
- Average lead score
- Response time (p50, p95, p99)
- Error rate
- Agent handoff success rate

**Business Metrics:**
- Total leads captured
- Leads by source (chat, voice)
- Conversion rate (leads → customers)
- Agent response time
- WhatsApp drip campaign engagement

### Alerts

**Critical:**
- Lead capture failure (alert immediately)
- Database connection failure
- OpenAI API errors > 10% in 5 minutes
- Response time > 10 seconds

**Warning:**
- Response time > 5 seconds
- Notification delivery failure
- Database query time > 500ms

### Logging

**Log Levels:**
- ERROR: Failures that need immediate attention
- WARNING: Issues that should be investigated
- INFO: Normal operations (lead captured, notification sent)
- DEBUG: Detailed information for troubleshooting

**What to Log:**
- All lead captures (with session_id)
- All agent responses (with timing)
- All notification attempts (success/failure)
- All errors with stack traces

---

## Security Considerations

### Authentication
- JWT tokens with 60-minute expiration
- Passwords hashed with bcrypt (cost factor 12)
- No password reset in Phase 1 (manual process)

### Authorization
- Admin endpoints protected with get_current_admin dependency
- Regular users have no authentication (anonymous chat)

### Input Validation
- All inputs validated with Pydantic schemas
- SQL injection prevented by SQLAlchemy ORM
- Rate limiting: 20 requests/minute per session

### Data Protection
- Secrets in .env (never commit)
- Database credentials rotated regularly
- HTTPS only in production
- No PII in logs

### Guardrails
- Input guardrail blocks off-topic messages
- Output guardrail prevents PII leaks
- Rate limiting prevents abuse

---

## Performance Optimization

### Database
- Indexes on filtered/sorted columns
- Connection pooling (SQLAlchemy default)
- Query optimization (use select, avoid N+1)
- Pagination on all list endpoints

### API
- Async operations for all I/O
- Fire-and-forget for notifications
- Use gpt-4o-mini for guardrails (cheaper, faster)
- Cache frequently accessed data (Redis)

### Frontend
- Code splitting (Next.js automatic)
- Image optimization (Next.js Image component)
- Lazy loading for chat history
- WebSocket for real-time updates

---

## Risk Management

See spec.md for detailed risks and mitigation strategies.

**Top 3 Risks:**
1. **Lead Capture Failure** - Mitigation: Comprehensive testing, monitoring
2. **OpenAI API Downtime** - Mitigation: Retry logic, friendly error messages
3. **Security Breach** - Mitigation: Security review, input validation, rate limiting

---

## Success Metrics

**Phase 1 Success:**
- ✅ Properties endpoint returns data
- ✅ Database migrations work
- ✅ Health check passes

**Phase 2 Success (CRITICAL):**
- ✅ Lead capture flow works end-to-end
- ✅ 90% of test conversations result in lead capture
- ✅ Notifications sent within 10 seconds
- ✅ Response time < 3 seconds

**Overall Success:**
- ✅ 15% of visitors provide contact info
- ✅ Average lead score > 60/100
- ✅ Agent response time < 24 hours
- ✅ System uptime > 99.5%

---

**Next Steps:**
1. Review and approve this plan
2. Break down into detailed tasks (tasks.md)
3. Define data models (data-model.md)
4. Begin Phase 1 implementation

**Approval Required From:**
- [ ] Backend Developer (Hamza)
- [ ] Agents Developer (Friend 1)
- [ ] Frontend Developer (Friend 2)
