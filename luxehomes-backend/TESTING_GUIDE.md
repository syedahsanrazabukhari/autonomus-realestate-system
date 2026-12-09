# 🚀 Quick Start - Testing Your LuxeHomes Agent System

Your multi-agent system is **complete and ready to test** with your real OpenAI API key!

## Step 1: Start the Server

Open a terminal and run:

```bash
cd luxehomes-backend
./start_server.sh
```

You should see:
```
🚀 Starting LuxeHomes Backend Server
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📦 Activating virtual environment...
✅ Environment configured

🌐 Starting server on http://localhost:8000
📚 API docs will be available at http://localhost:8000/docs

Press CTRL+C to stop the server
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

## Step 2: Test the Chat Endpoint

**In a NEW terminal**, run:

```bash
cd luxehomes-backend
source .venv/bin/activate
python test_live_chat.py
```

This will test the complete lead capture flow:
1. Initial greeting → Aria asks about budget
2. Provide budget → Aria asks about location
3. Provide location → Aria searches properties, asks for name
4. Provide name → Aria asks for phone
5. Provide phone → Aria asks for email
6. Provide email → **Lead captured!** ✅

## Step 3: Manual Testing

You can also test manually with cURL:

```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Hi, I want to buy a house in DHA",
    "session_id": "test-123"
  }'
```

## Step 4: View API Documentation

Open in your browser:
```
http://localhost:8000/docs
```

This shows all available endpoints with interactive testing.

---

## What to Test

### ✅ Lead Capture Flow
- Start a conversation
- Provide budget (e.g., "2 crore")
- Provide location (e.g., "DHA Phase 6")
- Provide name, phone, email
- Verify lead is captured

### ✅ Agent Handoffs
- Ask about scheduling a viewing → Booking Agent
- Ask about NOC or legal questions → Legal Agent
- Ask about company offices → FAQ Agent

### ✅ Session Persistence
- Start a conversation
- Stop the server (CTRL+C)
- Restart the server
- Continue the conversation with same session_id
- Context should be preserved

### ✅ Guardrails
- Send off-topic message (e.g., "What's the weather?")
- Should be blocked by relevance guardrail

---

## Monitoring Costs

Your OpenAI API usage:
- **Average cost per conversation:** ~$0.50
- **Model usage:**
  - Triage Agent: gpt-4o
  - Aria Agent: gpt-4o
  - Other agents: gpt-4o-mini

Monitor your usage at: https://platform.openai.com/usage

---

## Troubleshooting

### Server won't start
```bash
# Check if port 8000 is already in use
lsof -i :8000

# Kill any process using port 8000
kill -9 <PID>

# Try starting again
./start_server.sh
```

### "Missing credentials" error
```bash
# Verify API key is set
grep OPENAI_API_KEY .env

# Should show: OPENAI_API_KEY=sk-proj-...
```

### Agent not responding
- Check server logs for errors
- Verify OpenAI API key has credits
- Check OpenAI API status: https://status.openai.com

---

## Next Steps

Once testing is complete:

1. **Frontend Integration**
   - Connect your Next.js chat UI to `/api/chat`
   - Handle session management
   - Display lead capture status

2. **Admin Dashboard**
   - View captured leads
   - Track agent performance
   - Monitor costs

3. **Production Deployment**
   - Set up production environment
   - Configure monitoring
   - Set up CI/CD pipeline

---

## Need Help?

- **Documentation:** See `AGENTS.md`, `QUICKSTART.md`, `IMPLEMENTATION_SUMMARY.md`
- **Verification:** Run `python verify_system.py`
- **API Docs:** http://localhost:8000/docs

---

**Your AI-powered real estate platform is ready! 🎉**
