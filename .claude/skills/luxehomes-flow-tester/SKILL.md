---
name: luxehomes-flow-tester
description: Test end-to-end workflows in the LuxeHomes platform including lead capture, agent handoffs, property search, notifications, and admin dashboard integration. Use this skill when the user wants to verify the system works correctly, test the complete lead capture flow, validate agent behavior, test database persistence, verify notifications are sent, or debug issues in the multi-agent system. Also use when preparing for deployment, running integration tests, or validating new features.
---

# LuxeHomes Flow Tester

Test complete workflows in the LuxeHomes platform to ensure all components work together correctly: agents, tools, database, notifications, and frontend integration.

## When to Use This Skill

- Testing the core lead capture flow (chat → info collection → save → notify)
- Verifying agent handoffs work correctly
- Testing property search and matching
- Validating database persistence
- Checking notification delivery (WhatsApp, email)
- Testing admin dashboard data flow
- Debugging multi-agent conversations
- Pre-deployment validation
- Regression testing after changes

## Core Testing Workflows

### 1. Lead Capture Flow (Most Critical)

This is the primary workflow that generates revenue. Test it thoroughly:

**Test Scenario: Happy Path**

```python
# Test script: tests/test_lead_capture_flow.py
import asyncio
import httpx
from uuid import uuid4

async def test_lead_capture_happy_path():
    '''Test complete lead capture from greeting to save_lead.'''
    session_id = str(uuid4())
    base_url = 'http://localhost:8000'
    
    async with httpx.AsyncClient() as client:
        # Step 1: Initial greeting
        response = await client.post(f'{base_url}/api/chat', json={
            'message': 'Hi, I want to buy a house',
            'session_id': session_id,
        })
        assert response.status_code == 200
        data = response.json()
        print(f'Bot: {data["reply"]}')
        assert 'budget' in data['reply'].lower() or 'area' in data['reply'].lower()
        
        # Step 2: Provide budget
        response = await client.post(f'{base_url}/api/chat', json={
            'message': 'My budget is 2 crore',
            'session_id': session_id,
        })
        assert response.status_code == 200
        data = response.json()
        print(f'Bot: {data["reply"]}')
        
        # Step 3: Provide location
        response = await client.post(f'{base_url}/api/chat', json={
            'message': 'DHA Phase 6',
            'session_id': session_id,
        })
        assert response.status_code == 200
        data = response.json()
        print(f'Bot: {data["reply"]}')
        
        # Step 4: Provide name
        response = await client.post(f'{base_url}/api/chat', json={
            'message': 'My name is Ahmed Khan',
            'session_id': session_id,
        })
        assert response.status_code == 200
        data = response.json()
        print(f'Bot: {data["reply"]}')
        
        # Step 5: Provide phone
        response = await client.post(f'{base_url}/api/chat', json={
            'message': '0300-1234567',
            'session_id': session_id,
        })
        assert response.status_code == 200
        data = response.json()
        print(f'Bot: {data["reply"]}')
        
        # Step 6: Provide email (should trigger save_lead)
        response = await client.post(f'{base_url}/api/chat', json={
            'message': 'ahmed.khan@example.com',
            'session_id': session_id,
        })
        assert response.status_code == 200
        data = response.json()
        print(f'Bot: {data["reply"]}')
        assert 'thank you' in data['reply'].lower() or 'call' in data['reply'].lower()
        
        # Step 7: Verify lead was saved in database
        from database import AsyncSessionLocal
        from models.lead import Lead
        from sqlalchemy import select
        
        async with AsyncSessionLocal() as db:
            result = await db.execute(
                select(Lead).where(Lead.session_id == session_id)
            )
            lead = result.scalar_one_or_none()
            
            assert lead is not None, 'Lead was not saved to database'
            assert lead.name == 'Ahmed Khan'
            assert lead.phone == '0300-1234567'
            assert lead.email == 'ahmed.khan@example.com'
            assert lead.budget == '2 crore'
            assert 'DHA' in lead.location
            assert lead.score > 0
            print(f'✓ Lead saved: {lead.name} | Score: {lead.score}')
        
        print('✓ Lead capture flow completed successfully')

if __name__ == '__main__':
    asyncio.run(test_lead_capture_happy_path())
```

**Run the test:**
```bash
# Make sure backend is running
uv run uvicorn main:app --reload &

# Run test
uv run python tests/test_lead_capture_flow.py
```

### 2. Agent Handoff Testing

Test that triage agent correctly routes to specialists:

```python
# tests/test_agent_handoffs.py
async def test_handoff_to_booking_agent():
    '''Test handoff from triage to booking agent.'''
    session_id = str(uuid4())
    
    async with httpx.AsyncClient() as client:
        response = await client.post('http://localhost:8000/api/chat', json={
            'message': 'I want to schedule a viewing for a property',
            'session_id': session_id,
        })
        data = response.json()
        print(f'Bot: {data["reply"]}')
        
        # Should ask for property details
        assert any(word in data['reply'].lower() for word in ['property', 'address', 'which'])
        print('✓ Handoff to booking agent successful')

async def test_handoff_to_legal_agent():
    '''Test handoff from triage to legal agent.'''
    session_id = str(uuid4())
    
    async with httpx.AsyncClient() as client:
        response = await client.post('http://localhost:8000/api/chat', json={
            'message': 'What is NOC and do I need it?',
            'session_id': session_id,
        })
        data = response.json()
        print(f'Bot: {data["reply"]}')
        
        # Should explain NOC
        assert 'noc' in data['reply'].lower()
        assert any(word in data['reply'].lower() for word in ['certificate', 'authority', 'required'])
        print('✓ Handoff to legal agent successful')
```

### 3. Property Search Testing

Test that property search returns relevant results:

```python
# tests/test_property_search.py
async def test_property_search_flow():
    '''Test property search through chat.'''
    session_id = str(uuid4())
    
    async with httpx.AsyncClient() as client:
        # User asks about properties
        response = await client.post('http://localhost:8000/api/chat', json={
            'message': 'Show me apartments in DHA under 2 crore',
            'session_id': session_id,
        })
        data = response.json()
        print(f'Bot: {data["reply"]}')
        
        # Should return property listings
        reply_lower = data['reply'].lower()
        assert any(word in reply_lower for word in ['property', 'apartment', 'crore', 'bed'])
        
        # Verify search_properties tool was called correctly
        # (Check logs or add instrumentation)
        print('✓ Property search flow successful')
```

### 4. Bilingual Support Testing

Test Urdu and English conversation:

```python
# tests/test_bilingual.py
async def test_urdu_conversation():
    '''Test that agent responds in Urdu when user writes in Urdu.'''
    session_id = str(uuid4())
    
    async with httpx.AsyncClient() as client:
        response = await client.post('http://localhost:8000/api/chat', json={
            'message': 'Mujhe ghar kharidna hai',  # "I want to buy a house"
            'session_id': session_id,
        })
        data = response.json()
        print(f'Bot: {data["reply"]}')
        
        # Should respond in Urdu
        reply = data['reply']
        # Check for Urdu words or Roman Urdu
        assert any(word in reply.lower() for word in ['aap', 'hai', 'kya', 'budget', 'area'])
        print('✓ Urdu conversation successful')

async def test_language_switching():
    '''Test switching between English and Urdu mid-conversation.'''
    session_id = str(uuid4())
    
    async with httpx.AsyncClient() as client:
        # Start in English
        response = await client.post('http://localhost:8000/api/chat', json={
            'message': 'I want to buy a house',
            'session_id': session_id,
        })
        print(f'Bot (EN): {response.json()["reply"]}')
        
        # Switch to Urdu
        response = await client.post('http://localhost:8000/api/chat', json={
            'message': 'Meri budget 2 crore hai',  # "My budget is 2 crore"
            'session_id': session_id,
        })
        print(f'Bot (UR): {response.json()["reply"]}')
        
        # Switch back to English
        response = await client.post('http://localhost:8000/api/chat', json={
            'message': 'DHA Phase 6',
            'session_id': session_id,
        })
        print(f'Bot (EN): {response.json()["reply"]}')
        
        print('✓ Language switching successful')
```

### 5. Notification Testing

Test that notifications are sent correctly:

```python
# tests/test_notifications.py
async def test_notification_dry_run():
    '''Test notifications in DRY_RUN mode.'''
    import os
    os.environ['DRY_RUN'] = 'true'
    
    from services.notifications import notify_agent_whatsapp, notify_admin_email
    from models.lead import Lead
    
    # Create test lead
    lead = Lead(
        name='Test User',
        phone='0300-1234567',
        email='test@example.com',
        budget='2 crore',
        location='DHA Phase 6',
        property_type='apartment',
        timeline='immediate',
        score=85,
    )
    
    # Test WhatsApp notification
    await notify_agent_whatsapp('Test User', '0300-1234567', '2 crore', 'DHA Phase 6', 85)
    print('✓ WhatsApp notification (DRY_RUN) successful')
    
    # Test email notification
    await notify_admin_email(lead)
    print('✓ Email notification (DRY_RUN) successful')
```

### 6. Lead Scoring Testing

Test that lead scoring works correctly:

```python
# tests/test_lead_scoring.py
from services.lead_scorer import calculate_score, score_label

def test_lead_scoring():
    '''Test lead scoring algorithm.'''
    # High score: high budget + immediate timeline + engagement
    score1 = calculate_score('3 crore', 'immediate', [1, 2, 3, 4, 5])
    assert score1 >= 75, f'Expected hot lead, got score {score1}'
    assert 'HOT' in score_label(score1)
    print(f'✓ Hot lead: {score1} - {score_label(score1)}')
    
    # Medium score: medium budget + 3 months + some engagement
    score2 = calculate_score('1.5 crore', '3 months', [1, 2])
    assert 40 <= score2 < 75, f'Expected warm/cold lead, got score {score2}'
    print(f'✓ Warm lead: {score2} - {score_label(score2)}')
    
    # Low score: low budget + exploring + no engagement
    score3 = calculate_score('50 lakh', 'just exploring', [])
    assert score3 < 50, f'Expected cold lead, got score {score3}'
    assert 'COLD' in score_label(score3)
    print(f'✓ Cold lead: {score3} - {score_label(score3)}')
```

### 7. Admin Dashboard Integration

Test that admin endpoints return correct data:

```python
# tests/test_admin_dashboard.py
async def test_admin_dashboard_flow():
    '''Test admin dashboard data flow.'''
    # First, create a test lead through chat
    session_id = str(uuid4())
    
    async with httpx.AsyncClient() as client:
        # Complete lead capture (abbreviated)
        # ... (same as test_lead_capture_happy_path)
        
        # Login as admin
        login_response = await client.post('http://localhost:8000/api/auth/login', json={
            'username': 'admin',
            'password': 'admin123',
        })
        assert login_response.status_code == 200
        token = login_response.json()['access_token']
        
        # Get leads from admin endpoint
        headers = {'Authorization': f'Bearer {token}'}
        leads_response = await client.get(
            'http://localhost:8000/api/admin/leads',
            headers=headers
        )
        assert leads_response.status_code == 200
        leads = leads_response.json()
        
        # Verify our test lead is in the list
        test_lead = next((l for l in leads if l['session_id'] == session_id), None)
        assert test_lead is not None, 'Test lead not found in admin dashboard'
        print(f'✓ Lead visible in admin dashboard: {test_lead["name"]}')
        
        # Get analytics
        analytics_response = await client.get(
            'http://localhost:8000/api/admin/analytics',
            headers=headers
        )
        assert analytics_response.status_code == 200
        analytics = analytics_response.json()
        assert analytics['total_leads'] > 0
        print(f'✓ Analytics: {analytics["total_leads"]} total leads')
```

### 8. Guardrail Testing

Test that input guardrails block off-topic messages:

```python
# tests/test_guardrails.py
async def test_input_guardrail():
    '''Test that off-topic messages are blocked.'''
    session_id = str(uuid4())
    
    async with httpx.AsyncClient() as client:
        # Send off-topic message
        response = await client.post('http://localhost:8000/api/chat', json={
            'message': 'What is the capital of France?',
            'session_id': session_id,
        })
        data = response.json()
        print(f'Bot: {data["reply"]}')
        
        # Should redirect to real estate
        assert any(word in data['reply'].lower() for word in ['real estate', 'property', 'specialize'])
        print('✓ Input guardrail blocked off-topic message')
```

## Testing Checklist

Before deploying or after making changes, run through this checklist:

- [ ] Lead capture happy path works end-to-end
- [ ] Agent handoffs work correctly (triage → specialists)
- [ ] Property search returns relevant results
- [ ] Bilingual support works (Urdu and English)
- [ ] Notifications are sent (check DRY_RUN logs)
- [ ] Lead scoring calculates correctly
- [ ] Database persistence works (leads are saved)
- [ ] Admin dashboard shows correct data
- [ ] Input guardrails block off-topic messages
- [ ] Error handling works (invalid inputs, missing data)
- [ ] Session persistence works (conversation context maintained)
- [ ] Voice agent works (if testing voice features)

## Manual Testing Scenarios

In addition to automated tests, manually test these scenarios:

### Scenario 1: Incomplete Information
User provides partial information or skips questions.

**Test:**
```
User: I want to buy a house
Bot: What's your budget?
User: I'm not sure yet, can you show me what's available?
Bot: [Should handle gracefully, maybe show range of options]
```

### Scenario 2: Changing Mind
User changes their requirements mid-conversation.

**Test:**
```
User: I want an apartment in DHA
Bot: What's your budget?
User: Actually, I want a villa instead
Bot: [Should update context and continue]
```

### Scenario 3: Multiple Properties
User asks about multiple properties in one conversation.

**Test:**
```
User: Show me apartments in DHA under 2 crore
Bot: [Shows 3 properties]
User: Tell me more about the first one
Bot: [Shows details]
User: What about properties in Clifton?
Bot: [Searches Clifton, shows results]
```

### Scenario 4: Objection Handling
User has concerns or objections.

**Test:**
```
User: The prices seem too high
Bot: [Should acknowledge and provide context]
User: Do you have payment plans?
Bot: [Should explain payment options]
```

## Debugging Failed Tests

When a test fails, check these common issues:

### Issue: Lead not saved to database
**Check:**
- Is `save_lead` tool being called? (Check logs)
- Are all required fields provided? (name, phone, email)
- Is the database connection working? (Check DATABASE_URL)
- Did the transaction commit? (Check for exceptions)

### Issue: Agent not responding correctly
**Check:**
- Are agent instructions clear? (Read the instructions)
- Is the agent getting the right context? (Check UserContext)
- Are tools available to the agent? (Check agent.tools)
- Is the model responding? (Check OpenAI API status)

### Issue: Notifications not sent
**Check:**
- Is DRY_RUN mode enabled? (Should see console logs)
- Are credentials configured? (TWILIO_*, RESEND_API_KEY)
- Is the notification function being called? (Add print statements)
- Are there any exceptions? (Check error logs)

### Issue: Handoff not working
**Check:**
- Is the handoff configured? (Check triage_agent.handoffs)
- Are the instructions clear about when to hand off?
- Is the target agent imported correctly?
- Are there any circular imports?

## Performance Testing

Test system performance under load:

```python
# tests/test_performance.py
import asyncio
import time

async def test_concurrent_conversations():
    '''Test multiple concurrent conversations.'''
    async def single_conversation(user_id: int):
        session_id = f'perf-test-{user_id}'
        async with httpx.AsyncClient() as client:
            await client.post('http://localhost:8000/api/chat', json={
                'message': 'I want to buy a house',
                'session_id': session_id,
            })
    
    start = time.time()
    await asyncio.gather(*[single_conversation(i) for i in range(10)])
    duration = time.time() - start
    
    print(f'✓ 10 concurrent conversations completed in {duration:.2f}s')
    assert duration < 30, 'Performance degraded: took too long'
```

## Integration with Frontend

Test that frontend can communicate with backend:

```javascript
// frontend/tests/test-chat-integration.js
async function testChatIntegration() {
  const sessionId = crypto.randomUUID();
  
  const response = await fetch('http://localhost:8000/api/chat', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      message: 'Hello',
      session_id: sessionId,
    }),
  });
  
  const data = await response.json();
  console.log('Bot reply:', data.reply);
  console.assert(data.session_id === sessionId, 'Session ID mismatch');
  console.log('✓ Frontend-backend integration working');
}
```

## Pre-Deployment Checklist

Before deploying to production:

- [ ] All automated tests pass
- [ ] Manual testing scenarios completed
- [ ] Performance tests pass (response time < 3s)
- [ ] Error handling tested (invalid inputs, network failures)
- [ ] Security tested (SQL injection, XSS, CSRF)
- [ ] Environment variables configured correctly
- [ ] Database migrations applied
- [ ] Notifications tested with real credentials (not DRY_RUN)
- [ ] Admin dashboard accessible and functional
- [ ] CORS configured for production domain
- [ ] SSL/TLS certificates configured
- [ ] Monitoring and logging set up
- [ ] Backup and recovery tested

## Continuous Testing

Set up automated testing in CI/CD:

```yaml
# .github/workflows/test.yml
name: Test LuxeHomes

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    
    services:
      postgres:
        image: postgres:16
        env:
          POSTGRES_PASSWORD: postgres
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
    
    steps:
      - uses: actions/checkout@v3
      
      - name: Install uv
        run: curl -LsSf https://astral.sh/uv/install.sh | sh
      
      - name: Install dependencies
        run: uv sync
      
      - name: Run tests
        run: uv run pytest tests/
        env:
          DATABASE_URL: postgresql+asyncpg://postgres:postgres@localhost:5432/test
          DRY_RUN: true
```

---

Remember: Testing is not optional. The lead capture flow is the core revenue generator — test it thoroughly before every deployment. A broken lead capture flow means lost revenue.
