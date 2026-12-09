"""
Direct endpoint test to see actual error
"""
import asyncio
from fastapi.testclient import TestClient
from main import app

def test_chat_endpoint():
    """Test chat endpoint directly to see error"""
    client = TestClient(app)

    try:
        response = client.post(
            "/api/chat",
            json={
                "message": "Hello",
                "session_id": "test-direct-123"
            }
        )
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"Error: {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    test_chat_endpoint()
