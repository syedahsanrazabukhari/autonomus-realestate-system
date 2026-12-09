#!/usr/bin/env python3
"""
Test complete chat conversation flow
"""
import requests
import json
import uuid
import time

BASE_URL = "http://localhost:8000"
session_id = str(uuid.uuid4())

def send_message(message, session_id):
    """Send a chat message and return response"""
    print(f"\n{'='*60}")
    print(f"USER: {message}")
    print(f"{'='*60}")

    try:
        response = requests.post(
            f"{BASE_URL}/api/chat",
            json={
                "message": message,
                "session_id": session_id
            },
            timeout=30
        )

        print(f"Status: {response.status_code}")

        if response.status_code == 200:
            result = response.json()
            print(f"ARIA: {result.get('reply', 'No reply')}")
            print(f"Lead Captured: {result.get('lead_captured', False)}")
            return result
        else:
            print(f"ERROR: {response.text}")
            return None

    except Exception as e:
        print(f"EXCEPTION: {str(e)}")
        return None

def main():
    print("\n" + "="*60)
    print("LUXEHOMES CHAT FLOW TEST")
    print(f"Session ID: {session_id}")
    print("="*60)

    # Conversation flow
    messages = [
        "Hi, I want to buy a house",
        "My budget is 2 crore",
        "DHA Phase 6 Karachi",
        "My name is Ahmed Khan",
        "0300-1234567",
        "ahmed@example.com"
    ]

    for i, msg in enumerate(messages, 1):
        print(f"\n--- Turn {i}/6 ---")
        result = send_message(msg, session_id)

        if result and result.get('lead_captured'):
            print("\n🎉 LEAD CAPTURED SUCCESSFULLY!")
            break

        time.sleep(1)  # Brief pause between messages

    print("\n" + "="*60)
    print("TEST COMPLETE")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
