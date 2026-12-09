# LuxeHomes Pakistan - Quality Checklist

**Version:** 1.0.0  
**Date:** 2026-05-07  
**Purpose:** Quality gates and checklists for development, review, and deployment

---

## Pre-Commit Checklist

Run these checks before every commit:

### Code Quality
- [ ] Code follows project style guidelines (see constitution.md)
- [ ] Type hints added to all Python functions
- [ ] Docstrings added to all public functions
- [ ] No commented-out code (delete it)
- [ ] No print statements (use logging)
- [ ] No hardcoded values (use config/env)
- [ ] Variable names are meaningful (no single letters except loop counters)
- [ ] Functions are < 50 lines
- [ ] Max line length: 100 characters

### Security
- [ ] No secrets in code (.env file used)
- [ ] No API keys, tokens, or passwords
- [ ] No database credentials
- [ ] Input validation added (Pydantic schemas)
- [ ] SQL injection prevented (SQLAlchemy ORM)

### Testing
- [ ] Tests written for new code
- [ ] All tests pass: `uv run pytest`
- [ ] Test coverage maintained (> 70%)

### Linting
- [ ] No linting errors: `uv run ruff check .`
- [ ] Code formatted: `uv run ruff format .`
- [ ] Type checking passes: `uv run mypy .`

### Git
- [ ] Commit message is descriptive (not "fix bug" or "update")
- [ ] One logical change per commit
- [ ] No merge conflicts

---

## Pre-Pull Request Checklist

Run these checks before creating a PR:

### Functionality
- [ ] Feature works as expected
- [ ] Edge cases handled
- [ ] Error messages are user-friendly
- [ ] No console errors or warnings

### Testing
- [ ] All tests pass locally
- [ ] New tests added for new features
- [ ] Critical paths tested (especially lead capture)
- [ ] Manual testing completed

### Code Review Prep
- [ ] PR title is descriptive (< 70 characters)
- [ ] PR description explains what and why
- [ ] Related issue linked (if applicable)
- [ ] Screenshots/videos added (for UI changes)
- [ ] Breaking changes documented

### Documentation
- [ ] README updated (if needed)
- [ ] API docs updated (if endpoints changed)
- [ ] Comments added for complex logic
- [ ] CHANGELOG updated (if applicable)

### Database
- [ ] Migrations generated (if schema changed)
- [ ] Migrations tested on dev database
- [ ] Rollback tested (downgrade works)

### Dependencies
- [ ] New dependencies justified
- [ ] `uv.lock` updated
- [ ] No security vulnerabilities: `uv run pip-audit`

---

## Code Review Checklist

Use this when reviewing someone else's PR:

### Functionality
- [ ] Code does what PR description says
- [ ] Edge cases handled
- [ ] Error handling is appropriate
- [ ] No obvious bugs

### Code Quality
- [ ] Code is readable and maintainable
- [ ] No unnecessary complexity
- [ ] Follows project conventions
- [ ] No code duplication
- [ ] Functions have single responsibility

### Security
- [ ] No secrets in code
- [ ] Input validation present
- [ ] SQL injection prevented
- [ ] XSS prevented (frontend)
- [ ] Authentication/authorization correct

### Testing
- [ ] Tests are comprehensive
- [ ] Tests are meaningful (not just for coverage)
- [ ] Tests pass on CI/CD
- [ ] Critical paths tested

### Performance
- [ ] No obvious performance issues
- [ ] Database queries optimized
- [ ] Indexes used appropriately
- [ ] No N+1 queries

### Architecture
- [ ] Follows project architecture
- [ ] Doesn't break existing patterns
- [ ] Separation of concerns maintained
- [ ] Dependencies are appropriate

---

## Pre-Merge Checklist

Before merging a PR to main:

### Approval
- [ ] PR approved by at least 1 team member
- [ ] All review comments addressed
- [ ] No unresolved conversations

### CI/CD
- [ ] All CI/CD checks pass
- [ ] Tests pass on CI/CD
- [ ] Linting passes
- [ ] Build succeeds

### Conflicts
- [ ] No merge conflicts
- [ ] Rebased on latest main (if needed)

### Final Checks
- [ ] PR title and description accurate
- [ ] Commit history clean (squash if needed)
- [ ] Branch will be deleted after merge

---

## Pre-Deployment Checklist

Before deploying to production:

### Testing
- [ ] All tests pass on staging
- [ ] Manual testing completed on staging
- [ ] Lead capture flow tested end-to-end
- [ ] Critical paths verified
- [ ] Performance acceptable (< 3s response time)

### Database
- [ ] Migrations tested on staging
- [ ] Backup created before migration
- [ ] Rollback plan documented
- [ ] Data integrity verified

### Security
- [ ] Security review completed
- [ ] No secrets in code
- [ ] Environment variables configured
- [ ] HTTPS enabled
- [ ] CORS configured correctly

### Configuration
- [ ] Environment variables set in production
- [ ] Database connection string correct
- [ ] Redis connection string correct
- [ ] OpenAI API key configured
- [ ] Twilio credentials configured
- [ ] Resend API key configured

### Monitoring
- [ ] Logging configured
- [ ] Error tracking enabled (Sentry, etc.)
- [ ] Performance monitoring enabled
- [ ] Alerts configured

### Documentation
- [ ] Deployment steps documented
- [ ] Rollback procedure documented
- [ ] Runbooks updated
- [ ] Team notified of deployment

### Rollback Plan
- [ ] Previous version tagged
- [ ] Rollback steps documented
- [ ] Database rollback tested
- [ ] Team knows how to rollback

---

## Lead Capture Flow Checklist

**CRITICAL:** Test this flow after every change to agents, tools, or chat endpoint.

### Happy Path
- [ ] User starts conversation
- [ ] Triage agent greets warmly
- [ ] Aria agent collects budget
- [ ] Aria agent collects location
- [ ] Aria agent collects name
- [ ] Aria agent collects phone
- [ ] Aria agent collects email
- [ ] save_lead tool called automatically
- [ ] Lead saved to database with all fields
- [ ] Lead score calculated correctly
- [ ] WhatsApp notification sent to agent
- [ ] Email notification sent to admin
- [ ] User receives confirmation message

### Edge Cases
- [ ] User provides info out of order (works)
- [ ] User skips questions (agent asks again)
- [ ] User provides invalid phone (validation works)
- [ ] User provides invalid email (validation works)
- [ ] User switches language mid-conversation (works)
- [ ] User asks off-topic question (guardrail blocks)
- [ ] Database connection fails (error handled gracefully)
- [ ] OpenAI API fails (error handled gracefully)

### Performance
- [ ] Response time < 3 seconds (p95)
- [ ] No timeouts
- [ ] No memory leaks

---

## Bilingual Support Checklist

Test with both Urdu and English:

### English
- [ ] User writes in English → Agent responds in English
- [ ] Natural conversation flow
- [ ] Grammar and spelling correct

### Urdu
- [ ] User writes in Urdu → Agent responds in Urdu
- [ ] User writes in Roman Urdu → Agent responds in Urdu
- [ ] Natural conversation flow
- [ ] No English mixed in (unless technical terms)

### Language Switching
- [ ] User starts in English, switches to Urdu → Agent switches
- [ ] User starts in Urdu, switches to English → Agent switches
- [ ] Context maintained across language switch

---

## Security Checklist

### Authentication
- [ ] JWT tokens expire after 60 minutes
- [ ] Passwords hashed with bcrypt (cost factor 12)
- [ ] Invalid tokens rejected
- [ ] Expired tokens rejected

### Authorization
- [ ] Admin endpoints require JWT
- [ ] Regular users can't access admin endpoints
- [ ] Users can only access their own data

### Input Validation
- [ ] All inputs validated with Pydantic
- [ ] SQL injection prevented (SQLAlchemy ORM)
- [ ] XSS prevented (frontend sanitizes input)
- [ ] Rate limiting enabled (20 req/min per session)

### Data Protection
- [ ] Secrets in .env (not in code)
- [ ] No secrets in logs
- [ ] No PII in logs
- [ ] HTTPS only in production
- [ ] Database credentials rotated regularly

### Guardrails
- [ ] Input guardrail blocks off-topic messages
- [ ] Output guardrail prevents PII leaks
- [ ] Guardrails tested with edge cases

---

## Performance Checklist

### Response Times
- [ ] Chat endpoint: < 3 seconds (p95)
- [ ] Property search: < 1 second (p95)
- [ ] Admin dashboard: < 2 seconds (p95)
- [ ] WebSocket latency: < 500ms (p95)

### Database
- [ ] Queries use indexes
- [ ] No N+1 queries
- [ ] Query time < 100ms (p95)
- [ ] Connection pooling configured

### API
- [ ] Async operations for all I/O
- [ ] Fire-and-forget for notifications
- [ ] Pagination on all list endpoints
- [ ] Results limited (max 100)

### Caching
- [ ] Frequently accessed data cached (Redis)
- [ ] Cache invalidation works correctly
- [ ] Cache hit rate > 80%

---

## Accessibility Checklist

### Frontend
- [ ] Keyboard navigation works
- [ ] Screen reader compatible
- [ ] Color contrast meets WCAG 2.1 AA
- [ ] Focus indicators visible
- [ ] Alt text on images
- [ ] ARIA labels on interactive elements

### Chat Widget
- [ ] Keyboard accessible
- [ ] Screen reader announces messages
- [ ] Focus management correct
- [ ] Error messages announced

---

## Mobile Responsiveness Checklist

### Layout
- [ ] Works on mobile (320px width)
- [ ] Works on tablet (768px width)
- [ ] Works on desktop (1024px+ width)
- [ ] No horizontal scroll
- [ ] Touch targets > 44px

### Chat Widget
- [ ] Opens correctly on mobile
- [ ] Input field accessible
- [ ] Messages readable
- [ ] Send button accessible

### Property Pages
- [ ] Images load correctly
- [ ] Text readable
- [ ] Buttons accessible
- [ ] Forms work on mobile

---

## Notification Checklist

### WhatsApp
- [ ] Notification sent within 10 seconds
- [ ] Message includes: name, phone, budget, location, score
- [ ] Message format correct
- [ ] DRY_RUN mode works (logs instead of sending)
- [ ] Production mode works (actually sends)

### Email
- [ ] Email sent within 10 seconds
- [ ] HTML template renders correctly
- [ ] All lead details included
- [ ] Links work
- [ ] DRY_RUN mode works
- [ ] Production mode works

### Drip Campaign
- [ ] Day 0 message sent
- [ ] Day 1 message sent
- [ ] Day 3 message sent
- [ ] Day 5 message sent
- [ ] Day 7 message sent
- [ ] Opt-out works (STOP command)
- [ ] Unsubscribed users don't receive messages

---

## Admin Dashboard Checklist

### Authentication
- [ ] Login works
- [ ] Logout works
- [ ] Invalid credentials rejected
- [ ] Token expiration works

### Leads View
- [ ] All leads displayed
- [ ] Filters work (status, score, date)
- [ ] Sorting works
- [ ] Pagination works
- [ ] Lead details view works

### Kanban Board
- [ ] Leads organized by status
- [ ] Drag-and-drop works
- [ ] Status updates saved
- [ ] Real-time updates work (if implemented)

### Analytics
- [ ] Total leads correct
- [ ] Average score correct
- [ ] Charts render correctly
- [ ] Data updates in real-time

### Actions
- [ ] Update lead status works
- [ ] Add notes works
- [ ] Approve viewing works
- [ ] Export CSV works

---

## Voice AI Checklist

### Connection
- [ ] WebSocket connects successfully
- [ ] Audio streams bidirectionally
- [ ] Connection stable (no drops)
- [ ] Reconnection works (if disconnected)

### Audio Quality
- [ ] User audio clear
- [ ] Agent audio clear
- [ ] No echo or feedback
- [ ] Latency < 500ms

### Functionality
- [ ] Voice agent responds correctly
- [ ] Bilingual support works (Urdu + English)
- [ ] Lead capture works via voice
- [ ] Tool calls work (save_lead, search_properties)

### Edge Cases
- [ ] Background noise handled
- [ ] Silence handled (timeout)
- [ ] Interruptions handled
- [ ] Multiple speakers handled

---

## Deployment Checklist

### Pre-Deployment
- [ ] All tests pass on staging
- [ ] Manual testing completed
- [ ] Security review completed
- [ ] Performance acceptable
- [ ] Database backup created
- [ ] Rollback plan documented

### Deployment
- [ ] Environment variables configured
- [ ] Database migrations run
- [ ] Services restarted
- [ ] Health check passes
- [ ] Smoke tests pass

### Post-Deployment
- [ ] Monitor logs for errors
- [ ] Monitor response times
- [ ] Monitor error rates
- [ ] Test critical paths
- [ ] Notify team of deployment

### Rollback (if needed)
- [ ] Revert code deployment
- [ ] Rollback database migration
- [ ] Verify rollback successful
- [ ] Investigate issue
- [ ] Document what went wrong

---

## Weekly Maintenance Checklist

Run these checks weekly:

### Health
- [ ] All services running
- [ ] No errors in logs
- [ ] Response times acceptable
- [ ] Database size reasonable

### Security
- [ ] No security vulnerabilities: `uv run pip-audit`
- [ ] Dependencies up to date
- [ ] SSL certificate valid
- [ ] Secrets rotated (if needed)

### Performance
- [ ] Response times within targets
- [ ] Database queries optimized
- [ ] Cache hit rate > 80%
- [ ] No memory leaks

### Data
- [ ] Database backup successful
- [ ] Backup restore tested (monthly)
- [ ] Data integrity verified
- [ ] Old data archived (if needed)

### Monitoring
- [ ] Alerts working
- [ ] Logs being collected
- [ ] Metrics being tracked
- [ ] Dashboards up to date

---

## Monthly Review Checklist

Run these checks monthly:

### Metrics
- [ ] Lead capture rate (target: 15%)
- [ ] Average lead score (target: 60/100)
- [ ] Response time (target: < 3s)
- [ ] Conversion rate (target: 5%)
- [ ] Agent response time (target: < 24h)

### Security
- [ ] Security audit completed
- [ ] Vulnerabilities patched
- [ ] Access logs reviewed
- [ ] Secrets rotated

### Performance
- [ ] Load testing completed
- [ ] Bottlenecks identified
- [ ] Optimizations implemented
- [ ] Capacity planning updated

### Documentation
- [ ] README up to date
- [ ] API docs up to date
- [ ] Runbooks up to date
- [ ] Architecture diagrams up to date

### Team
- [ ] Retrospective held
- [ ] Lessons learned documented
- [ ] Process improvements identified
- [ ] Training needs identified

---

**Remember:** Quality is not an accident. It's the result of consistent, disciplined practices. Use these checklists religiously.

**Last Updated:** 2026-05-07  
**Next Review:** After Phase 1 completion
