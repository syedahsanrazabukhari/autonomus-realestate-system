#!/usr/bin/env python3
"""
Simple direct test - one message at a time with manual inspection
"""

import httpx
import time

BASE_URL = "http://localhost:8000"
SESSION_ID = f"debug-{int(time.time())}"

def send(msg):
    print(f"\n👤 USER: {msg}")
    response = httpx.post(
        f"{BASE_URL}/api/chat",
        json={
            "message": msg,
            "session_id": SESSION_ID,
            "referrer": "/",
            "viewed_ids": []
        },
        timeout=60
    )

    if response.status_code == 200:
        data = response.json()
        print(f"🤖 ARIA: {data['reply']}")
        print(f"📊 Lead captured: {data.get('lead_captured', False)}")
        return data
    else:
        print(f"❌ Error: {response.status_code}")
        return None

print(f"Session ID: {SESSION_ID}\n")
print("="*80)

# Test 1: Initial greeting
send("Hi, I want to buy a house")
time.sleep(2)

# Test 2: Budget
send("My budget is 2 crore")
time.sleep(2)

# Test 3: Location
send("DHA Phase 6 Karachi")
time.sleep(2)

# Test 4: Name - THIS IS WHERE IT FAILS
send("My name is Ahmed Khan")
time.sleep(2)

# Test 5: Phone
send("0300-1234567")
time.sleep(2)

# Test 6: Email
send("ahmed.khan@example.com")

print("\n" + "="*80)
print(f"\nCheck logs: grep '{SESSION_ID}' server.log | grep -E 'update_user_info|save_lead'")
