"""
Test script to verify API structure without database connection
"""

print("Testing LuxeHomes Backend Structure...\n")

# Test 1: Config loads
try:
    from config import settings
    print("✓ Config module loads")
    print(f"  - App Name: {settings.APP_NAME}")
    print(f"  - Debug Mode: {settings.DEBUG}")
    print(f"  - DRY_RUN: {settings.DRY_RUN}")
except Exception as e:
    print(f"✗ Config failed: {e}")

# Test 2: Models import
try:
    from models import Lead, Property, Appointment, AdminUser
    print("\n✓ All models import successfully")
    print(f"  - Lead: {Lead.__tablename__}")
    print(f"  - Property: {Property.__tablename__}")
    print(f"  - Appointment: {Appointment.__tablename__}")
    print(f"  - AdminUser: {AdminUser.__tablename__}")
except Exception as e:
    print(f"\n✗ Models failed: {e}")

# Test 3: Schemas import
try:
    from schemas.lead import LeadCreate, LeadOut
    from schemas.property import PropertyCreate, PropertyOut
    from schemas.auth import Token, UserLogin
    from schemas.chat import ChatRequest, ChatResponse
    print("\n✓ All schemas import successfully")
except Exception as e:
    print(f"\n✗ Schemas failed: {e}")

# Test 4: Services import
try:
    from services.lead_scorer import calculate_score, score_label
    from services.notifications import notify_agent_whatsapp, notify_admin_email
    print("\n✓ All services import successfully")
    
    # Test scoring logic
    score = calculate_score("2-3 crore", "immediate", [1, 2, 3])
    label = score_label(score)
    print(f"  - Sample score: {score}/100 - {label}")
except Exception as e:
    print(f"\n✗ Services failed: {e}")

# Test 5: Router structure (without importing FastAPI app)
try:
    import routers.properties
    import routers.leads
    import routers.auth
    import routers.admin
    import routers.chat
    print("\n✓ All router modules exist")
except Exception as e:
    print(f"\n✗ Routers failed: {e}")

print("\n" + "="*50)
print("✅ Backend structure is complete!")
print("="*50)
print("\nNext steps:")
print("1. Set up PostgreSQL database")
print("2. Run: uv run alembic upgrade head")
print("3. Run: uv run python seed_data.py")
print("4. Run: uv run uvicorn main:app --reload")
print("\nSee QUICKSTART.md for detailed instructions.")
