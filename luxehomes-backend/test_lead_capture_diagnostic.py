"""
Detailed Lead Capture Diagnostic Test
Shows exactly what's happening at each step
"""
import asyncio
import httpx
import uuid
from sqlalchemy import select
from database import AsyncSessionLocal
from models.lead import Lead
from models.chat_session import ChatSession

BASE_URL = "http://localhost:8000"

async def test_lead_capture_detailed():
    """Detailed step-by-step lead capture test with database checks"""

    session_id = str(uuid.uuid4())
    print(f"\n{'='*60}")
    print(f"DETAILED LEAD CAPTURE DIAGNOSTIC")
    print(f"Session ID: {session_id}")
    print(f"{'='*60}\n")

    async with httpx.AsyncClient(timeout=30.0) as client:

        # Step 1: Express interest
        print("STEP 1: Express buying interest")
        print("-" * 60)
        response = await client.post(f"{BASE_URL}/api/chat", json={
            "message": "I want to buy a house in DHA Phase 6",
            "session_id": session_id
        })
        data = response.json()
        print(f"User: I want to buy a house in DHA Phase 6")
        print(f"Agent: {data.get('reply', '')[:100]}...")
        print(f"Lead captured: {data.get('lead_captured', False)}")

        # Check context in DB
        async with AsyncSessionLocal() as db:
            result = await db.execute(
                select(ChatSession).where(ChatSession.session_id == session_id)
            )
            session = result.scalar_one_or_none()
            if session:
                ctx = session.context_data
                print(f"Context: name={ctx.get('collected_name')}, phone={ctx.get('collected_phone')}, email={ctx.get('collected_email')}")

        # Step 2: Provide budget
        print("\nSTEP 2: Provide budget")
        print("-" * 60)
        response = await client.post(f"{BASE_URL}/api/chat", json={
            "message": "My budget is 2 crore",
            "session_id": session_id
        })
        data = response.json()
        print(f"User: My budget is 2 crore")
        print(f"Agent: {data.get('reply', '')[:100]}...")
        print(f"Lead captured: {data.get('lead_captured', False)}")

        async with AsyncSessionLocal() as db:
            result = await db.execute(
                select(ChatSession).where(ChatSession.session_id == session_id)
            )
            session = result.scalar_one_or_none()
            if session:
                ctx = session.context_data
                print(f"Context: budget={ctx.get('budget')}, name={ctx.get('collected_name')}, phone={ctx.get('collected_phone')}, email={ctx.get('collected_email')}")

        # Step 3: Provide name
        print("\nSTEP 3: Provide name")
        print("-" * 60)
        response = await client.post(f"{BASE_URL}/api/chat", json={
            "message": "My name is Ahmed Khan",
            "session_id": session_id
        })
        data = response.json()
        print(f"User: My name is Ahmed Khan")
        print(f"Agent: {data.get('reply', '')[:100]}...")
        print(f"Lead captured: {data.get('lead_captured', False)}")

        async with AsyncSessionLocal() as db:
            result = await db.execute(
                select(ChatSession).where(ChatSession.session_id == session_id)
            )
            session = result.scalar_one_or_none()
            if session:
                ctx = session.context_data
                print(f"Context: name={ctx.get('collected_name')}, phone={ctx.get('collected_phone')}, email={ctx.get('collected_email')}")

        # Step 4: Provide phone
        print("\nSTEP 4: Provide phone")
        print("-" * 60)
        response = await client.post(f"{BASE_URL}/api/chat", json={
            "message": "My phone is 0300-1234567",
            "session_id": session_id
        })
        data = response.json()
        print(f"User: My phone is 0300-1234567")
        print(f"Agent: {data.get('reply', '')[:100]}...")
        print(f"Lead captured: {data.get('lead_captured', False)}")

        async with AsyncSessionLocal() as db:
            result = await db.execute(
                select(ChatSession).where(ChatSession.session_id == session_id)
            )
            session = result.scalar_one_or_none()
            if session:
                ctx = session.context_data
                print(f"Context: name={ctx.get('collected_name')}, phone={ctx.get('collected_phone')}, email={ctx.get('collected_email')}")

        # Step 5: Provide email (should trigger save_lead)
        print("\nSTEP 5: Provide email (SHOULD TRIGGER SAVE_LEAD)")
        print("-" * 60)
        response = await client.post(f"{BASE_URL}/api/chat", json={
            "message": "My email is ahmed.khan@example.com",
            "session_id": session_id
        })
        data = response.json()
        print(f"User: My email is ahmed.khan@example.com")
        print(f"Agent: {data.get('reply', '')[:100]}...")
        print(f"Lead captured: {data.get('lead_captured', False)}")

        async with AsyncSessionLocal() as db:
            result = await db.execute(
                select(ChatSession).where(ChatSession.session_id == session_id)
            )
            session = result.scalar_one_or_none()
            if session:
                ctx = session.context_data
                print(f"Context: name={ctx.get('collected_name')}, phone={ctx.get('collected_phone')}, email={ctx.get('collected_email')}")

        # Check if lead was saved to database
        print("\nCHECKING DATABASE FOR LEAD...")
        print("-" * 60)
        async with AsyncSessionLocal() as db:
            result = await db.execute(
                select(Lead).where(Lead.session_id == session_id)
            )
            lead = result.scalar_one_or_none()

            if lead:
                print(f"✅ LEAD FOUND IN DATABASE!")
                print(f"   ID: {lead.id}")
                print(f"   Name: {lead.name}")
                print(f"   Phone: {lead.phone}")
                print(f"   Email: {lead.email}")
                print(f"   Budget: {lead.budget}")
                print(f"   Location: {lead.location}")
                print(f"   Score: {lead.score}")
                print(f"   Status: {lead.status}")
            else:
                print(f"❌ NO LEAD FOUND IN DATABASE")
                print(f"   This means save_lead tool was NOT called")

        print(f"\n{'='*60}")
        print(f"DIAGNOSIS COMPLETE")
        print(f"{'='*60}\n")

if __name__ == '__main__':
    asyncio.run(test_lead_capture_detailed())
