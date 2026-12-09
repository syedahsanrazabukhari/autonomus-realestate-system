# LuxeHomes Pakistan Constitution
**AI-Powered Real Estate Platform - Autonomous Lead Generation System**

## Core Principles

### I. AI-First Architecture (NON-NEGOTIABLE)
**Multi-agent system with clear separation of concerns**

- **Triage Agent** routes all conversations to specialist agents
- **Specialist Agents** (Aria, Property, Booking, Legal, FAQ) handle specific domains
- **Function Tools** are the ONLY bridge between LLM and database/external services
- **LLM never touches database directly** - all operations through Python function tools
- **Guardrails** protect against off-topic conversations and data leaks
- **Context persistence** across conversation turns using SQLAlchemySession

**Why:** Prevents hallucination, ensures data integrity, enables testing of each component independently.

---

### II. Autonomous Lead Capture (REVENUE-CRITICAL)
**The lead capture flow is the primary revenue generator - treat it as mission-critical**

- **Natural conversation** - no forms, collect info through chat (name, phone, email, budget, location, timeline)
- **One question at a time** - never ask multiple questions in one response
- **Immediate save** - call save_lead tool as soon as name + phone + email are collected
- **Instant notifications** - WhatsApp to agent + email to admin within seconds
- **Lead scoring** - automatic 0-100 score based on budget, timeline, engagement
- **24/7 operation** - system must work without human intervention

**Testing requirement:** Lead capture flow MUST be tested end-to-end after every change. A broken lead capture flow = lost revenue.

---

### III. Bilingual Support (MARKET REQUIREMENT)
**Urdu + English support is mandatory for all customer-facing agents**

- **Language detection** - respond in the language the user writes in
- **Roman Urdu support** - handle transliterated Urdu (e.g., "Mujhe ghar chahiye")
- **Natural switching** - users can switch languages mid-conversation
- **Consistent terminology** - maintain glossary of real estate terms in both languages
- **Voice support** - bilingual voice agent using gpt-realtime-1.5

**Why:** Pakistan market requires Urdu support. English-only = excluding 70% of potential customers.

---

### IV. Security & Privacy (DATA PROTECTION)
**Handling sensitive user data requires strict security measures**

**Input Security:**
- All user inputs validated with Pydantic schemas
- SQL injection prevention (use SQLAlchemy parameterized queries)
- Rate limiting on all public endpoints (20 requests/minute per session)
- Input guardrails block off-topic and malicious messages

**Output Security:**
- Output guardrails prevent PII leaks (other users' data)
- No API keys, tokens, or credentials in responses
- No internal system information exposed
- JWT tokens for admin authentication (60-minute expiration)

**Data Storage:**
- Passwords hashed with bcrypt (never store plaintext)
- Secrets in .env file (never commit to git)
- Database credentials rotated regularly
- Soft deletes for important data (no hard deletes)

**Why:** Real estate platform handles sensitive personal and financial information. Security breach = loss of trust + legal liability.

---

### V. Team Separation & Collaboration
**Three-person team with clear boundaries**

**Roles:**
- **Backend/Endpoints** (Hamza) - FastAPI routers, database, authentication, testing
- **Agents** (Friend 1) - OpenAI Agents SDK, function tools, guardrails, agent logic
- **Frontend** (Friend 2) - Next.js, UI components, chat widget, admin dashboard

**Boundaries:**
- Backend owns: routers/, models/, schemas/, database.py, main.py
- Agents own: agents/, tools/, guardrails/
- Frontend owns: luxehomes-frontend/ (separate repo/folder)

**Integration Points:**
- Backend exposes REST API + WebSocket endpoints
- Agents integrate via routers/chat.py and routers/voice.py
- Frontend consumes API endpoints

**Communication:**
- API contracts defined in schemas/ (Pydantic models)
- Changes to API require team notification
- Breaking changes require version bump

**Why:** Clear boundaries prevent merge conflicts and enable parallel development.

---

### VI. Testing Requirements
**Different components require different testing strategies**

**Critical Path Testing (MANDATORY):**
- Lead capture flow (end-to-end)
- Agent handoffs (triage → specialists)
- Property search (database queries)
- Authentication (JWT token flow)
- Notifications (WhatsApp + email delivery)

**Unit Testing (RECOMMENDED):**
- Function tools (save_lead, search_properties, etc.)
- Lead scoring algorithm
- Pydantic schema validation
- Database models

**Integration Testing (BEFORE DEPLOYMENT):**
- Full conversation flows
- Database persistence
- External API calls (Twilio, Resend)
- WebSocket connections

**Testing Environment:**
- Use DRY_RUN=true for all external services during development
- Separate test database (never test on production)
- Mock external APIs when possible
- Test with real data formats

**Why:** Lead capture is revenue-critical. Bugs in production = lost customers.

---

### VII. Performance Standards
**Response time directly impacts user experience and conversion**

**Response Time Targets:**
- Chat endpoint: < 3 seconds (p95)
- Property search: < 1 second (p95)
- Admin dashboard: < 2 seconds (p95)
- WebSocket latency: < 500ms (p95)

**Optimization Strategies:**
- Database indexes on filtered columns (status, score, created_at)
- Pagination on all list endpoints (max 100 results)
- Async operations for all I/O (database, API calls)
- Fire-and-forget for notifications (don't block response)
- Use gpt-4o-mini for guardrails (10x cheaper, 2x faster)

**Monitoring:**
- Log all agent responses with timestamps
- Track lead capture success rate
- Monitor notification delivery rate
- Alert on response time > 5 seconds

**Why:** Slow responses = users abandon conversation = lost leads.

---

### VIII. Database Safety
**Prevent data corruption and ensure recoverability**

**Migration Safety:**
- Always review auto-generated Alembic migrations
- Test migrations on dev database first
- Write reversible migrations (proper downgrade)
- Never delete columns without rollback plan
- Add nullable columns first, then make non-nullable in separate migration

**Query Safety:**
- Use SQLAlchemy ORM (prevents SQL injection)
- Always use async operations (AsyncSession)
- Limit query results (prevent memory exhaustion)
- Use transactions for multi-step operations
- Handle database errors gracefully (don't expose to user)

**Backup & Recovery:**
- Daily database backups
- Test restore process monthly
- Keep backups for 30 days
- Document recovery procedures

**Why:** Database is single source of truth. Data loss = business loss.

---

## Technology Stack

### Backend
- **Language:** Python 3.13
- **Package Manager:** uv (replaces pip + venv)
- **Framework:** FastAPI (async)
- **Database:** PostgreSQL 16 + SQLAlchemy (async) + Alembic
- **Cache:** Redis 7
- **Authentication:** JWT (python-jose + passlib)

### AI & Agents
- **SDK:** OpenAI Agents SDK
- **Models:** gpt-4o (chat), gpt-realtime-1.5 (voice), gpt-4o-mini (guardrails)
- **Architecture:** Multi-agent with handoffs
- **Memory:** SQLAlchemySession (conversation persistence)

### Frontend
- **Framework:** Next.js 14 (App Router)
- **Language:** TypeScript
- **Styling:** Tailwind CSS
- **UI Components:** Radix UI + Framer Motion
- **Authentication:** NextAuth

### External Services
- **WhatsApp:** Twilio
- **Email:** Resend
- **Maps:** Google Places API (future)

### Development Tools
- **Testing:** pytest + pytest-asyncio + httpx
- **Linting:** ruff
- **Type Checking:** mypy (backend), TypeScript (frontend)
- **Version Control:** Git + GitHub

**Why these choices:** Modern, async-first, type-safe, well-documented, active communities.

---

## Development Workflow

### Implementation Order (16 Steps)
**Follow the blueprint's Section 15 strictly - each step builds on the previous**

1. UV setup + folder structure
2. Environment + config
3. Database models + Alembic
4. FastAPI main + health check
5. Properties router (first endpoint)
6. Function tools (save_lead, search_properties, etc.)
7. Context + agents (Aria, Triage, etc.)
8. Guardrails (relevance, safety)
9. Chat router + session
10. Lead scorer + notifications
11. Admin router + auth
12. Voice agent WebSocket
13. Next.js frontend
14. Admin dashboard UI
15. End-to-end testing
16. Deployment

**Why this order:** Dependencies flow naturally. Can't test endpoints without creating them first.

---

### Code Quality Standards

**Python (Backend & Agents):**
- Type hints on all functions
- Docstrings on all public functions
- Max line length: 100 characters
- Use async/await for all I/O
- No print statements (use logging)
- No hardcoded values (use config/env)

**TypeScript (Frontend):**
- Strict mode enabled
- No `any` types (use proper types)
- Components in separate files
- Props interfaces defined
- Use async/await (no callbacks)

**General:**
- Meaningful variable names (no single letters except loop counters)
- Functions do one thing (single responsibility)
- Max function length: 50 lines
- Comments explain WHY, not WHAT
- No commented-out code (delete it)

---

### Git Workflow

**Branching:**
- `main` - production-ready code
- `dev` - integration branch
- `feature/[name]` - feature branches
- `fix/[name]` - bug fix branches

**Commits:**
- Descriptive commit messages (not "fix bug" or "update")
- One logical change per commit
- Co-authored-by: Claude when AI-assisted

**Pull Requests:**
- Create PR from feature branch to dev
- Require 1 approval before merge
- Run tests before merging
- Delete branch after merge

**Never:**
- Commit secrets (.env file)
- Force push to main
- Commit directly to main
- Skip tests

---

### Skills Usage

**Use project skills for consistency:**
- `luxehomes-endpoint-builder` - Creating new API endpoints
- `luxehomes-database-model` - Creating models and migrations
- `luxehomes-flow-tester` - Testing workflows
- `luxehomes-notification-template` - Creating notification templates

**Use plugins when needed:**
- `context7` - Fetch latest library docs
- `superpowers:verification-before-completion` - Before claiming work is done
- `security-guidance` - Security review
- `code-review` - Before merging PRs

---

## Quality Gates

### Before Committing
- [ ] Code follows style guidelines
- [ ] Type hints added (Python)
- [ ] No secrets in code
- [ ] Tests pass locally
- [ ] No console.log or print statements

### Before Creating PR
- [ ] All tests pass
- [ ] No linting errors
- [ ] Descriptive PR title and description
- [ ] Related issue linked (if applicable)

### Before Merging
- [ ] PR approved by team member
- [ ] CI/CD pipeline passes
- [ ] No merge conflicts
- [ ] Documentation updated (if needed)

### Before Deploying
- [ ] All tests pass on staging
- [ ] Lead capture flow tested end-to-end
- [ ] Security review completed
- [ ] Database migrations tested
- [ ] Rollback plan documented
- [ ] Monitoring alerts configured

---

## Governance

**Constitution Authority:**
- This constitution supersedes all other practices
- All code reviews must verify compliance
- Deviations require documented justification
- Amendments require team consensus

**Amendment Process:**
1. Propose change with rationale
2. Team discussion and approval
3. Update constitution.md
4. Update related documentation
5. Communicate to all team members

**Enforcement:**
- Code reviews check compliance
- CI/CD enforces automated checks
- Team members can flag violations
- Repeated violations require team discussion

---

**Version:** 1.0.0  
**Ratified:** 2026-05-07  
**Last Amended:** 2026-05-07  
**Team:** Hamza (Backend/Endpoints), Friend 1 (Agents), Friend 2 (Frontend)
