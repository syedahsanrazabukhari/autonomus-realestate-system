# LuxeHomes Pakistan - Project Specification

**Version:** 1.0.0  
**Date:** 2026-05-07  
**Status:** In Development  
**Team:** 3 developers (Backend/Endpoints, Agents, Frontend)

---

## Executive Summary

LuxeHomes Pakistan is an AI-powered real estate platform that autonomously converts website visitors into qualified leads 24/7 without human intervention. The system uses a multi-agent AI chatbot (Aria) that speaks Urdu and English, captures contact information naturally through conversation, scores leads by urgency, and notifies the sales team instantly via WhatsApp.

**Tagline:** "Your properties sell 24/7 — even while you sleep."

---

## Problem Statement

Traditional real estate websites in Pakistan face several challenges:
1. **Lead Loss:** Visitors browse properties but leave without contacting agents (70-80% bounce rate)
2. **Language Barrier:** English-only interfaces exclude Urdu-speaking majority
3. **Manual Follow-up:** Agents must manually track and follow up with leads
4. **24/7 Availability:** No one available to answer queries outside business hours
5. **Lead Qualification:** Agents waste time on unqualified leads

---

## Solution Overview

LuxeHomes solves these problems with an autonomous AI system:

### Core Features

**1. Multi-Agent AI Chatbot (Aria)**
- Natural conversation in Urdu and English
- Collects name, phone, email, budget, location, property type, timeline
- No forms - information gathered through chat
- Specialist agents for different domains (property search, booking, legal, FAQ)

**2. Autonomous Lead Capture**
- Captures leads 24/7 without human intervention
- Saves to database immediately when contact info is complete
- Calculates lead score (0-100) based on budget, timeline, engagement
- Routes hot leads (75+) for immediate call, warm leads (50-74) for 24h follow-up

**3. Instant Notifications**
- WhatsApp notification to sales agent within seconds
- Email notification to admin with full lead details
- Includes lead score and recommended action

**4. Voice AI**
- Real-time voice chatbot using OpenAI gpt-realtime-1.5
- Bilingual voice support (Urdu + English)
- Natural speech patterns, no robotic responses

**5. Property Search**
- AI searches database during conversation
- Returns matching properties based on budget, location, bedrooms
- Shows max 3 properties at a time for conversational flow

**6. Admin CRM Dashboard**
- Kanban-style lead pipeline (New → Contacted → Closed)
- Lead scoring visualization
- Quick actions (call, WhatsApp, email)
- Analytics and insights

**7. WhatsApp Drip Campaign**
- 7-day automated follow-up sequence for cold/warm leads
- Personalized messages based on preferences
- Opt-out handling

---

## User Stories

### Primary Users: Property Buyers/Renters

**US-1: As a property buyer, I want to chat with an AI assistant in Urdu so I can find properties in my preferred language**
- Acceptance: User can write in Urdu/Roman Urdu and get responses in Urdu
- Acceptance: User can switch between Urdu and English mid-conversation

**US-2: As a property buyer, I want to search for properties by budget and location so I can find options that match my needs**
- Acceptance: User can specify budget (e.g., "2 crore") and location (e.g., "DHA Phase 6")
- Acceptance: System returns 3 relevant properties with details

**US-3: As a property buyer, I want to provide my contact information naturally through conversation so I don't have to fill forms**
- Acceptance: System asks for name, phone, email one at a time
- Acceptance: System doesn't ask for information already provided
- Acceptance: Contact info is saved to database

**US-4: As a property buyer, I want to schedule a property viewing so I can see the property in person**
- Acceptance: User can request viewing through chat
- Acceptance: System collects viewing preferences (date, time)
- Acceptance: Admin receives viewing request for approval

**US-5: As a property buyer, I want to ask legal questions about property buying so I can understand the process**
- Acceptance: User can ask about NOC, title deed, stamp duty, etc.
- Acceptance: System provides clear explanations in simple language

### Secondary Users: Sales Agents

**US-6: As a sales agent, I want to receive instant WhatsApp notifications when a lead is captured so I can follow up quickly**
- Acceptance: WhatsApp notification sent within 10 seconds of lead capture
- Acceptance: Notification includes name, phone, budget, location, score

**US-7: As a sales agent, I want to see lead scores so I can prioritize hot leads**
- Acceptance: Each lead has a score (0-100)
- Acceptance: Hot leads (75+) are highlighted
- Acceptance: Score is based on budget, timeline, engagement

**US-8: As a sales agent, I want to view all leads in a Kanban board so I can track their status**
- Acceptance: Leads organized by status (New, Contacted, Closed)
- Acceptance: Drag-and-drop to change status
- Acceptance: Quick actions available (call, WhatsApp, email)

### Tertiary Users: Admin

**US-9: As an admin, I want to view analytics on lead capture so I can measure system performance**
- Acceptance: Dashboard shows total leads, conversion rate, average score
- Acceptance: Charts show leads over time
- Acceptance: Breakdown by source (chat, voice)

**US-10: As an admin, I want to approve property viewing requests so I can coordinate with agents**
- Acceptance: Pending viewing requests shown in dashboard
- Acceptance: Admin can approve/reject with one click
- Acceptance: Approval triggers confirmation to user

---

## Functional Requirements

### FR-1: Chat System
- **FR-1.1:** Support text-based chat via WebSocket or REST API
- **FR-1.2:** Maintain conversation context across multiple messages
- **FR-1.3:** Support session persistence (user can leave and return)
- **FR-1.4:** Response time < 3 seconds (p95)

### FR-2: Multi-Agent System
- **FR-2.1:** Triage agent routes conversations to specialists
- **FR-2.2:** Aria agent handles lead capture
- **FR-2.3:** Property agent handles property search
- **FR-2.4:** Booking agent handles viewing requests
- **FR-2.5:** Legal agent handles legal questions
- **FR-2.6:** FAQ agent handles general questions
- **FR-2.7:** Agents can hand off to each other seamlessly

### FR-3: Lead Capture
- **FR-3.1:** Collect name, phone, email, budget, location, property type, timeline
- **FR-3.2:** Collect information one piece at a time
- **FR-3.3:** Don't ask for information already provided
- **FR-3.4:** Save lead to database when name + phone + email are collected
- **FR-3.5:** Calculate lead score (0-100)
- **FR-3.6:** Send WhatsApp notification to agent
- **FR-3.7:** Send email notification to admin

### FR-4: Property Search
- **FR-4.1:** Search by budget, location, bedrooms, property type
- **FR-4.2:** Return max 3 properties per query
- **FR-4.3:** Show property details (price, beds, area, location)
- **FR-4.4:** Mark verified properties
- **FR-4.5:** Search response time < 1 second

### FR-5: Bilingual Support
- **FR-5.1:** Detect user language (Urdu, English, Roman Urdu)
- **FR-5.2:** Respond in detected language
- **FR-5.3:** Support language switching mid-conversation
- **FR-5.4:** Maintain natural conversation flow in both languages

### FR-6: Voice AI
- **FR-6.1:** Real-time voice chat via WebSocket
- **FR-6.2:** Bilingual voice support (Urdu + English)
- **FR-6.3:** Voice responses max 2 sentences
- **FR-6.4:** No markdown or formatting in voice responses
- **FR-6.5:** WebSocket latency < 500ms

### FR-7: Admin Dashboard
- **FR-7.1:** JWT authentication for admin access
- **FR-7.2:** Kanban board for lead pipeline
- **FR-7.3:** Lead detail view with full conversation history
- **FR-7.4:** Analytics dashboard (total leads, conversion rate, etc.)
- **FR-7.5:** Approve/reject viewing requests
- **FR-7.6:** Export leads as CSV

### FR-8: Notifications
- **FR-8.1:** WhatsApp notification to agent on lead capture
- **FR-8.2:** Email notification to admin on lead capture
- **FR-8.3:** 7-day WhatsApp drip campaign for cold/warm leads
- **FR-8.4:** Opt-out handling (STOP command)
- **FR-8.5:** Notification delivery within 10 seconds

---

## Non-Functional Requirements

### NFR-1: Performance
- Chat response time: < 3 seconds (p95)
- Property search: < 1 second (p95)
- Admin dashboard load: < 2 seconds (p95)
- WebSocket latency: < 500ms (p95)
- Database query time: < 100ms (p95)

### NFR-2: Scalability
- Support 100 concurrent chat sessions
- Handle 1000 leads per day
- Database can store 100,000+ leads
- Support 10 admin users

### NFR-3: Reliability
- 99.5% uptime (excluding planned maintenance)
- Automatic retry for failed notifications
- Graceful degradation if OpenAI API is down
- Database backups every 24 hours

### NFR-4: Security
- All passwords hashed with bcrypt
- JWT tokens expire after 60 minutes
- Rate limiting: 20 requests/minute per session
- Input validation on all endpoints
- No secrets in code (use .env)
- HTTPS only in production

### NFR-5: Usability
- Chat widget loads in < 1 second
- Mobile-responsive design
- Clear error messages
- Accessible (WCAG 2.1 AA)

### NFR-6: Maintainability
- Code coverage > 70%
- Type hints on all Python functions
- API documentation (FastAPI auto-docs)
- Clear commit messages
- No commented-out code

---

## Success Criteria

### Phase 1: MVP (Weeks 1-4)
- ✅ Lead capture flow works end-to-end
- ✅ Aria agent collects all required information
- ✅ Leads saved to database with scores
- ✅ WhatsApp notifications sent to agent
- ✅ Property search returns relevant results
- ✅ Admin can view leads in dashboard

### Phase 2: Enhancement (Weeks 5-8)
- ✅ Voice AI working (Urdu + English)
- ✅ WhatsApp drip campaign active
- ✅ Admin dashboard with Kanban board
- ✅ Viewing request approval workflow
- ✅ Analytics dashboard

### Phase 3: Optimization (Weeks 9-12)
- ✅ Response time < 3 seconds consistently
- ✅ Lead capture success rate > 80%
- ✅ Agent response time < 24 hours
- ✅ User satisfaction > 4/5

### Key Metrics
- **Lead Capture Rate:** % of visitors who provide contact info (Target: 15%)
- **Lead Quality Score:** Average lead score (Target: 60/100)
- **Response Time:** p95 chat response time (Target: < 3s)
- **Conversion Rate:** % of leads that become customers (Target: 5%)
- **Agent Response Time:** Time to first contact (Target: < 24h)

---

## Out of Scope (Phase 1)

- ❌ Payment processing
- ❌ Property listing management (admin adds properties manually)
- ❌ User accounts for buyers (anonymous chat only)
- ❌ Mobile apps (web only)
- ❌ Video calls
- ❌ Document upload
- ❌ Mortgage calculator (future)
- ❌ Neighborhood scores (future)
- ❌ ROI calculator (future)

---

## Risks & Mitigation

### Risk 1: OpenAI API Downtime
**Impact:** High - System can't function without AI  
**Probability:** Low  
**Mitigation:** 
- Implement retry logic with exponential backoff
- Show friendly error message to users
- Queue messages for processing when API returns

### Risk 2: Lead Capture Failure
**Impact:** Critical - Lost revenue  
**Probability:** Medium  
**Mitigation:**
- Comprehensive testing of lead capture flow
- Monitoring and alerts on save_lead failures
- Manual lead entry as backup

### Risk 3: WhatsApp Notification Failure
**Impact:** High - Agents don't know about leads  
**Probability:** Low  
**Mitigation:**
- Retry failed notifications
- Email as backup notification channel
- Dashboard shows all leads regardless of notification status

### Risk 4: Database Performance
**Impact:** Medium - Slow responses  
**Probability:** Medium  
**Mitigation:**
- Proper indexing on filtered columns
- Query optimization
- Connection pooling
- Caching for frequently accessed data

### Risk 5: Security Breach
**Impact:** Critical - Loss of trust, legal liability  
**Probability:** Low  
**Mitigation:**
- Security review before deployment
- Regular security audits
- Input validation and sanitization
- Rate limiting
- Secrets management

---

## Dependencies

### External Services
- OpenAI API (gpt-4o, gpt-realtime-1.5, gpt-4o-mini)
- Twilio (WhatsApp notifications)
- Resend (Email notifications)
- PostgreSQL database
- Redis cache

### Internal Dependencies
- Backend team must complete endpoints before frontend integration
- Agents team must complete agents before backend integration
- Database models must be created before endpoints

---

## Assumptions

1. Users have internet access (mobile data or WiFi)
2. Users have WhatsApp installed (for notifications)
3. Sales agents respond to leads within 24 hours
4. Property data is manually entered by admin (no MLS integration)
5. Pakistan market (Urdu + English sufficient)
6. Web-only (no mobile apps in Phase 1)

---

## Glossary

- **Aria:** The main AI chatbot agent for lead capture
- **Lead:** A potential customer who has provided contact information
- **Lead Score:** 0-100 score indicating lead quality (budget + timeline + engagement)
- **Hot Lead:** Score 75-100, requires immediate call
- **Warm Lead:** Score 50-74, requires 24h follow-up
- **Cold Lead:** Score 0-49, enters drip campaign
- **Triage Agent:** Entry point agent that routes to specialists
- **Function Tool:** Python function that agents call to interact with database/APIs
- **Guardrail:** Safety check that blocks off-topic or unsafe messages
- **DRY_RUN:** Development mode that logs notifications without sending them

---

**Next Steps:**
1. Review and approve this specification
2. Create implementation plan (plan.md)
3. Break down into tasks (tasks.md)
4. Define data models (data-model.md)
5. Begin implementation

**Approval Required From:**
- [ ] Backend Developer (Hamza)
- [ ] Agents Developer (Friend 1)
- [ ] Frontend Developer (Friend 2)
