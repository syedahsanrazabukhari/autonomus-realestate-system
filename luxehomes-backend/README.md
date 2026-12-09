# 🏠 LuxeHomes Backend - AI-Powered Real Estate Platform

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.122-green.svg)](https://fastapi.tiangolo.com/)
[![OpenAI Agents SDK](https://img.shields.io/badge/OpenAI%20Agents-0.16-orange.svg)](https://github.com/openai/agents-sdk)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-14+-blue.svg)](https://www.postgresql.org/)

Complete backend API for LuxeHomes Pakistan with **OpenAI Agents SDK** multi-agent system for intelligent lead capture and customer service.

---

## 🎯 What This Is

A production-ready FastAPI backend featuring:

- **Multi-Agent AI System** - 5 specialized agents for different customer needs
- **Intelligent Lead Capture** - Conversational lead collection (not forms)
- **Property Search** - AI-powered property recommendations
- **Session Persistence** - Conversations survive server restarts
- **Cost Optimized** - Smart model selection (gpt-4o + gpt-4o-mini)
- **Bilingual** - Supports English and Urdu

---

## 🚀 Quick Start

### Prerequisites
- Python 3.13+
- PostgreSQL 14+
- OpenAI API key

### Installation

```bash
# 1. Navigate to backend
cd luxehomes-backend

# 2. Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements-core.txt

# 4. Configure environment
cp .env.example .env
# Edit .env and set DATABASE_URL, OPENAI_API_KEY, SECRET_KEY

# 5. Create database
psql -U postgres -c "CREATE DATABASE luxehomes;"

# 6. Run migrations
alembic upgrade head

# 7. Start server
uvicorn main:app --reload
```

Server runs at: **http://localhost:8000**

### Verify Installation

```bash
# Run comprehensive verification
python verify_system.py

# Test chat endpoint
python test_chat_integration.py

# View API docs
open http://localhost:8000/docs
```

---

## 🤖 Multi-Agent System

### Architecture

```
User Message
    ↓
Relevance Guardrail (blocks off-topic)
    ↓
Triage Agent (routes to specialist)
    ↓
┌───────────┼───────────┬──────────┐
↓           ↓           ↓          ↓
Aria     Booking    Legal      FAQ
Agent    Agent      Agent      Agent
```

### Agents

| Agent | Role | Model | Cost/1K |
|-------|------|-------|---------|
| **Triage** | Routes conversations | gpt-4o | $0.15 |
| **Aria** | Lead capture + property search | gpt-4o | $0.30 |
| **Booking** | Schedule viewings | gpt-4o-mini | $0.02 |
| **Legal** | Legal questions | gpt-4o-mini | $0.02 |
| **FAQ** | Company info | gpt-4o-mini | $0.02 |

**Average cost per conversation: ~$0.50**

### Example Conversation

```
User: "Hi, I want to buy a house"
Aria: "Assalam o Alaikum! What's your budget?"

User: "2 crore"
Aria: "Which area are you interested in?"

User: "DHA Phase 6 Karachi"
Aria: [Shows 3 properties] "What's your name?"

User: "Ahmed Khan"
Aria: "Great! What's your phone number?"

User: "0300-1234567"
Aria: "And your email?"

User: "ahmed@example.com"
Aria: "Thank you Ahmed! Our agent will call you within 24 hours."
✅ Lead captured!
```

---

## 📡 API Endpoints

### Chat
- `POST /api/chat` - Chat with AI agents

### Properties
- `GET /api/properties` - List properties
- `GET /api/properties/{id}` - Get property details
- `POST /api/properties` - Create property (admin)

### Leads
- `GET /api/leads` - List leads (admin)
- `GET /api/leads/{id}` - Get lead details (admin)
- `PATCH /api/leads/{id}` - Update lead status (admin)

### Admin
- `POST /api/admin/login` - Admin login
- `GET /api/admin/dashboard` - Dashboard stats

**Full API docs:** http://localhost:8000/docs

---

## 📁 Project Structure

```
luxehomes-backend/
├── agent_definitions/      # OpenAI Agents SDK agents
│   ├── aria_agent.py      # Lead capture + property search
│   ├── triage_agent.py    # Routes to specialists
│   ├── booking_agent.py   # Schedule viewings
│   ├── legal_agent.py     # Legal questions
│   ├── faq_agent.py       # Company info
│   └── context.py         # UserContext model
├── guardrails/            # Input validation
│   └── relevance_guard.py # Blocks off-topic messages
├── tools/                 # Agent function tools
│   ├── save_lead.py       # Save qualified leads
│   ├── search_properties.py
│   ├── get_property_detail.py
│   └── schedule_viewing.py
├── models/                # SQLAlchemy models
│   ├── lead.py
│   ├── property.py
│   ├── chat_session.py    # Agent context persistence
│   └── ...
├── routers/               # FastAPI routes
│   ├── chat.py            # Agent chat endpoint
│   ├── properties.py
│   ├── leads.py
│   └── ...
├── services/              # Business logic
├── alembic/              # Database migrations
├── main.py               # FastAPI app
└── config.py             # Settings
```

---

## 🧪 Testing

### Manual Testing
```bash
# Start server
uvicorn main:app --reload

# In another terminal
python test_chat_integration.py
```

### Test Chat Endpoint
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Hi, I want to buy a house in DHA",
    "session_id": "test-123"
  }'
```

### Verification
```bash
python verify_system.py
```

---

## 🔧 Configuration

### Required Environment Variables
```bash
DATABASE_URL=postgresql+asyncpg://postgres:password@localhost:5432/luxehomes
OPENAI_API_KEY=sk-proj-your-key-here
SECRET_KEY=your-secret-key-here
```

### Optional (for notifications)
```bash
TWILIO_ACCOUNT_SID=your-twilio-sid
TWILIO_AUTH_TOKEN=your-twilio-token
RESEND_API_KEY=your-resend-key
```

---

## 📚 Documentation

- **[AGENTS.md](./AGENTS.md)** - Comprehensive agent system documentation
- **[QUICKSTART.md](./QUICKSTART.md)** - Detailed setup guide
- **[IMPLEMENTATION_SUMMARY.md](./IMPLEMENTATION_SUMMARY.md)** - Technical details
- **[API Docs](http://localhost:8000/docs)** - Interactive API documentation

---

## 🚢 Production Deployment

### Environment Setup
```bash
DEBUG=false
DRY_RUN=false
DATABASE_URL=postgresql+asyncpg://user:pass@prod-db:5432/luxehomes
FRONTEND_URL=https://luxehomes.pk
BACKEND_URL=https://api.luxehomes.pk
```

### Vercel Services

The root `vercel.json` deploys the frontend and backend as services in one
Vercel project. The frontend is public at `/`; `/api/*` and `/health` route to
the FastAPI service, whose entrypoint is `main:app`. Set the Vercel project root
to the repository root. Add the required backend environment variables in
Vercel, including `DATABASE_URL`, `DATABASE_URL_SYNC`, `REDIS_URL`,
`OPENAI_API_KEY`, and `SECRET_KEY`. Set `FRONTEND_URL` to the frontend origin;
multiple allowed origins can be comma-separated. Run `alembic upgrade head`
against the production database before serving traffic.

### Run with Gunicorn
```bash
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker
```

### Database Backups
```bash
pg_dump luxehomes > backup.sql
```

---

## 📈 Monitoring

### Key Metrics
- Lead capture rate (% of sessions that capture name+phone+email)
- Average messages to capture
- Agent handoff accuracy
- Response latency
- OpenAI API costs

### Logs
```bash
tail -f logs/app.log
```

---

## 🐛 Troubleshooting

### "cannot import name 'Agent'"
**Fix**: We use `agent_definitions/` instead of `agents/` to avoid SDK conflict

### "Connection refused" on database
**Fix**: Check PostgreSQL is running
```bash
sudo systemctl status postgresql
```

### "OpenAI API error"
**Check**:
1. API key is valid
2. API key has credits
3. No rate limits hit

### Session not persisting
**Fix**: Run migrations
```bash
alembic upgrade head
```

---

## 🎯 Next Steps

### Immediate
- ✅ Test with real OpenAI API key
- ✅ Verify lead capture flow
- ✅ Test all agent handoffs

### Short-term
- Frontend integration (Next.js chat UI)
- Admin dashboard for leads
- Analytics tracking

### Long-term
- Voice integration (OpenAI Realtime API)
- A/B testing framework
- Multi-language support

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests: `python verify_system.py`
5. Submit a pull request

---

## 📄 License

Proprietary - LuxeHomes Pakistan

---

## 📞 Support

For issues or questions:
1. Check documentation in `AGENTS.md` and `QUICKSTART.md`
2. Run verification: `python verify_system.py`
3. Check logs for errors

---

**Built with ❤️ using OpenAI Agents SDK**

*Last updated: 2026-05-08*
