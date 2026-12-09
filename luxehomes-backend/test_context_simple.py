"""
Simple focused test for context persistence
"""
import asyncio
import httpx
import uuid

BASE_URL = "http://localhost:8000"

async def test_context_persistence():
    """Test if context persists across multiple requests"""

    session_id = str(uuid.uuid4())

    print("\n" + "="*60)
    print("CONTEXT PERSISTENCE TEST")
    print("="*60 + "\n")

    async with httpx.AsyncClient(timeout=30.0) as client:

        # Request 1: Provide name
        print("Request 1: Providing name...")
        response = await client.post(f"{BASE_URL}/api/chat", json={
            "message": "My name is Ahmed Khan",
            "session_id": session_id
        })
        data = response.json()
        print(f"Response: {data['reply'][:80]}...")
        print(f"Lead captured: {data['lead_captured']}")

        # Request 2: Provide phone
        print("\nRequest 2: Providing phone...")
        response = await client.post(f"{BASE_URL}/api/chat", json={
            "message": "My phone is 0300-1234567",
            "session_id": session_id
        })
        data = response.json()
        print(f"Response: {data['reply'][:80]}...")
        print(f"Lead captured: {data['lead_captured']}")

        # Request 3: Provide email (should trigger save_lead if context persisted)
        print("\nRequest 3: Providing email...")
        response = await client.post(f"{BASE_URL}/api/chat", json={
            "message": "My email is ahmed@example.com",
            "session_id": session_id
        })
        data = response.json()
        print(f"Response: {data['reply'][:80]}...")
        print(f"Lead captured: {data['lead_captured']}")

        # Check database
        print("\n" + "-"*60)
        print("Checking database...")
        from sqlalchemy import select
        from database import AsyncSessionLocal
        from models.lead import Lead
        from models.chat_session import ChatSession

        async with AsyncSessionLocal() as db:
            # Check chat session context
            result = await db.execute(
                select(ChatSession).where(ChatSession.session_id == session_id)
            )
            session = result.scalar_one_or_none()
            if session:
                ctx = session.context_data
                print(f"\nContext in DB:")
                print(f"  Name: {ctx.get('collected_name')}")
                print(f"  Phone: {ctx.get('collected_phone')}")
                print(f"  Email: {ctx.get('collected_email')}")

            # Check if lead was saved
            result = await db.execute(
                select(Lead).where(Lead.session_id == session_id)
            )
            lead = result.scalar_one_or_none()

            if lead:
                print(f"\n✅ SUCCESS: Lead found in database!")
                print(f"   Name: {lead.name}")
                print(f"   Phone: {lead.phone}")
                print(f"   Email: {lead.email}")
            else:
                print(f"\n❌ FAILURE: No lead found in database")
                print(f"   Context persistence is NOT working")

        print("\n" + "="*60 + "\n")

if __name__ == '__main__':
    asyncio.run(test_context_persistence())
