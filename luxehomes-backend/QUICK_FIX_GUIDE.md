# Quick Fix Guide - Get LuxeHomes Backend Working

## Problem
Chat endpoint failing with: "This model does not support response format `json_schema`"

## Root Cause
Groq API doesn't support structured outputs required by OpenAI Agents SDK.

## Solution (Choose One)

### Option 1: Use OpenAI API (RECOMMENDED)

1. Get OpenAI API key from https://platform.openai.com

2. Update `.env`:
```bash
# Change these lines:
API_PROVIDER=openai
OPENAI_API_KEY=sk-proj-YOUR_REAL_OPENAI_KEY_HERE
OPENAI_MODEL=gpt-4o
```

3. Restart server:
```bash
pkill -f uvicorn
source .venv/bin/activate
uvicorn main:app --reload
```

4. Test:
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hi", "session_id": "test-123"}'
```

**Cost:** ~$0.50 per conversation  
**Time:** 5 minutes

---

### Option 2: Check Groq Structured Output Support

1. Visit: https://console.groq.com/docs/structured-outputs

2. Find models that support `json_schema`

3. Update `.env`:
```bash
GROQ_MODEL=<supported-model-name>
```

4. Restart and test

**Cost:** Free/cheap  
**Time:** 15 minutes  
**Risk:** May still have compatibility issues

---

## Fix Admin Authentication (Python 3.14 Issue)

### Downgrade to Python 3.12

```bash
cd luxehomes-backend
uv python install 3.12
uv venv --python 3.12
source .venv/bin/activate
uv pip install -r requirements.txt
```

### Create Admin User

```bash
python create_admin_user.py
```

**Credentials:**
- Username: `admin`
- Password: `admin123`

---

## Verify Everything Works

```bash
# 1. Health check
curl http://localhost:8000/health

# 2. Properties
curl http://localhost:8000/api/properties

# 3. Chat (should work after OpenAI API fix)
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hi, I want to buy a house", "session_id": "test-001"}'

# 4. Admin login
curl -X POST http://localhost:8000/api/auth/login \
  -d "username=admin&password=admin123"
```

---

## Expected Results

✅ Health check returns 200  
✅ Properties returns 10 items  
✅ Chat returns agent response (not error)  
✅ Login returns JWT token

---

## Still Having Issues?

Check logs:
```bash
tail -f /tmp/server-final-fixed.log
```

Common errors:
- "model_not_found" → Wrong API key or model name
- "json_schema not supported" → Still using Groq
- "bcrypt error" → Still on Python 3.14

---

**Quick Start:** Just do Option 1 (OpenAI API) - it's the fastest path to working system.
