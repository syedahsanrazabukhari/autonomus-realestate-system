# LuxeHomes Backend - Quick Start Guide

## What's Been Built

✅ **Complete FastAPI Backend Infrastructure**
- All database models (Lead, Property, Appointment, AdminUser)
- All API routers (Properties, Leads, Admin, Auth, Chat stub)
- JWT authentication with password hashing
- Lead scoring algorithm
- Notification services (WhatsApp + Email with DRY_RUN mode)
- Database migrations with Alembic
- Seed data script with 10 sample properties

## Next Steps

### 1. Set Up PostgreSQL

**Option A: Local PostgreSQL**
```bash
# Install PostgreSQL (if not installed)
# Ubuntu/Debian:
sudo apt install postgresql postgresql-contrib

# macOS:
brew install postgresql

# Start PostgreSQL
sudo service postgresql start  # Linux
brew services start postgresql  # macOS

# Create database
createdb luxehomes
```

**Option B: Docker PostgreSQL**
```bash
docker run --name luxehomes-postgres \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_DB=luxehomes \
  -p 5432:5432 \
  -d postgres:16
```

### 2. Update .env File

Edit `.env` and update the database credentials:
```env
DATABASE_URL=postgresql+asyncpg://postgres:YOUR_PASSWORD@localhost:5432/luxehomes
DATABASE_URL_SYNC=postgresql://postgres:YOUR_PASSWORD@localhost:5432/luxehomes
```

### 3. Run Migrations

```bash
# Generate migration (if not already done)
uv run alembic revision --autogenerate -m "initial_tables"

# Apply migrations
uv run alembic upgrade head
```

### 4. Seed Sample Data

```bash
uv run python seed_data.py
```

This creates:
- 10 sample properties (apartments, villas, plots)
- 1 admin user (username: admin, password: admin123)

### 5. Start the Server

```bash
uv run uvicorn main:app --reload --port 8000
```

### 6. Test the API

Open your browser:
- API Docs: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

Try these endpoints:
```bash
# Get all properties
curl http://localhost:8000/api/properties

# Get properties in DHA
curl "http://localhost:8000/api/properties?city_area=DHA"

# Create a lead
curl -X POST http://localhost:8000/api/leads \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Ahmed Khan",
    "phone": "0300-1234567",
    "email": "ahmed@example.com",
    "budget": "2-3 crore",
    "location": "DHA Phase 6",
    "property_type": "apartment",
    "timeline": "immediate"
  }'

# Login as admin
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=admin123"
```

## For Your Friends

### Agent Developer (OpenAI SDK Integration)

**What's ready for you:**
- Chat endpoint stub at `routers/chat.py`
- All function tools defined in `tools/` directory
- Database models and schemas ready
- Session management structure in place

**What you need to do:**
1. Install OpenAI Agents SDK: `uv add openai-agents`
2. Implement agents in `agents/` directory following blueprint Section 07
3. Replace the stub in `routers/chat.py` with actual agent integration
4. Test with the chat endpoint

**Key files to modify:**
- `routers/chat.py` - Replace stub with Runner.run()
- `agents/triage_agent.py` - Entry point agent
- `agents/aria_agent.py` - Lead capture agent
- `tools/save_lead.py` - Already implemented, just use it

### Frontend Developer (Next.js)

**What's ready for you:**
- All API endpoints documented at http://localhost:8000/docs
- CORS configured for http://localhost:3000
- JWT authentication ready
- Sample data seeded

**API Base URL:** `http://localhost:8000/api`

**Key endpoints:**
- Properties: `GET /api/properties`
- Single property: `GET /api/properties/{id}`
- Create lead: `POST /api/leads`
- Chat (will be functional after agent integration): `POST /api/chat`
- Admin login: `POST /api/auth/login`
- Admin dashboard: `GET /api/admin/analytics`

**Authentication:**
1. Login to get JWT token
2. Include in headers: `Authorization: Bearer {token}`
3. Use for all `/api/admin/*` endpoints

## Troubleshooting

### Database connection error
- Check PostgreSQL is running: `pg_isready`
- Verify credentials in `.env`
- Test connection: `psql -U postgres -d luxehomes`

### Import errors
- Run `uv sync` to ensure all dependencies are installed
- Check Python version: `uv run python --version` (should be 3.13+)

### Migration errors
- Drop and recreate database if needed: `dropdb luxehomes && createdb luxehomes`
- Delete `alembic/versions/*.py` files and regenerate

## Production Deployment

Before deploying:
1. Change `SECRET_KEY` in `.env` (use `openssl rand -hex 32`)
2. Change admin password
3. Set `DRY_RUN=false` to enable real notifications
4. Add real Twilio and Resend API keys
5. Use production database (not localhost)
6. Set `DEBUG=false`

## Questions?

Refer to:
- `README.md` - Full documentation
- `LuxeHomes_Master_Blueprint.md` - Complete implementation guide
- http://localhost:8000/docs - Interactive API documentation
