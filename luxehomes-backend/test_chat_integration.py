"""
Quick integration test for the chat endpoint with agents.

Run this after starting the server:
    uvicorn main:app --reload

Then in another terminal:
    python test_chat_integration.py
"""
import requests
import uuid

BASE_URL = 'http://localhost:8000'

def test_chat_flow():
    """Test a complete conversation flow with Aria"""
    session_id = str(uuid.uuid4())

    print(f"🧪 Testing chat integration with session: {session_id}\n")

    # Test 1: Initial greeting
    print("1️⃣ Sending initial message...")
    response = requests.post(
        f'{BASE_URL}/api/chat',
        json={
            'message': 'Hi, I want to buy a house',
            'session_id': session_id,
            'referrer': '/',
            'viewed_ids': []
        }
    )

    if response.status_code == 200:
        data = response.json()
        print(f"✅ Response: {data['reply'][:100]}...")
        print(f"   Lead captured: {data['lead_captured']}\n")
    else:
        print(f"❌ Failed: {response.status_code} - {response.text}\n")
        return

    # Test 2: Provide budget
    print("2️⃣ Providing budget...")
    response = requests.post(
        f'{BASE_URL}/api/chat',
        json={
            'message': 'My budget is 2 crore',
            'session_id': session_id,
        }
    )

    if response.status_code == 200:
        data = response.json()
        print(f"✅ Response: {data['reply'][:100]}...")
        print(f"   Lead captured: {data['lead_captured']}\n")
    else:
        print(f"❌ Failed: {response.status_code} - {response.text}\n")
        return

    # Test 3: Provide location
    print("3️⃣ Providing location...")
    response = requests.post(
        f'{BASE_URL}/api/chat',
        json={
            'message': 'I prefer DHA Phase 6 Karachi',
            'session_id': session_id,
        }
    )

    if response.status_code == 200:
        data = response.json()
        print(f"✅ Response: {data['reply'][:100]}...")
        print(f"   Lead captured: {data['lead_captured']}\n")
    else:
        print(f"❌ Failed: {response.status_code} - {response.text}\n")
        return

    print("✅ All tests passed! The chat integration is working.\n")
    print("📝 Next steps:")
    print("   - Test with real OpenAI API key")
    print("   - Test lead capture flow (name, phone, email)")
    print("   - Test property search functionality")
    print("   - Test agent handoffs (booking, legal, FAQ)")

if __name__ == '__main__':
    try:
        # Check if server is running
        health = requests.get(f'{BASE_URL}/health', timeout=2)
        if health.status_code == 200:
            print("✅ Server is running\n")
            test_chat_flow()
        else:
            print("❌ Server returned unexpected status")
    except requests.exceptions.ConnectionError:
        print("❌ Server is not running. Start it with:")
        print("   uvicorn main:app --reload")
    except Exception as e:
        print(f"❌ Error: {e}")
