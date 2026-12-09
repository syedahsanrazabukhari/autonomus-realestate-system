#!/usr/bin/env python3
"""
Test Context Updates - Verify update_user_info tool works correctly

This script tests that Aria properly updates context (budget, location, etc.)
as information is collected, not just when save_lead is called.
"""

import requests
import json
import time
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
import sys

sys.path.insert(0, '/mnt/d/hamza/luxehomes-os/luxehomes-backend')
from config import settings
from models.chat_session import ChatSession

BASE_URL = 'http://localhost:8000'

def check_context_in_db(session_id):
    """Check what's stored in the database for this session"""
    engine = create_engine(settings.DATABASE_URL_SYNC)
    with Session(engine) as db:
        result = db.execute(select(ChatSession).where(ChatSession.session_id == session_id))
        session = result.scalar_one_or_none()

        if session:
            return session.context_data
        return None

def test_context_updates():
    """Test that context is updated incrementally"""
    session_id = f'context-test-{int(time.time())}'

    print("🧪 Testing Incremental Context Updates")
    print("=" * 70)
    print(f"Session ID: {session_id}\n")

    # Test 1: Initial greeting
    print("1️⃣  Initial greeting")
    print("   User: Hi, I want to buy a house")

    response = requests.post(
        f'{BASE_URL}/api/chat',
        json={'message': 'Hi, I want to buy a house', 'session_id': session_id},
        timeout=30
    )

    if response.status_code == 200:
        data = response.json()
        print(f"   ✅ Response: {data['reply'][:100]}...")

        context = check_context_in_db(session_id)
        print(f"   📊 Context in DB: budget={context.get('budget')}, location={context.get('location')}")
        print()
    else:
        print(f"   ❌ Failed: {response.status_code}")
        return False

    time.sleep(2)

    # Test 2: Provide budget (should call update_user_info)
    print("2️⃣  Provide budget (should call update_user_info)")
    print("   User: My budget is 2 crore")

    response = requests.post(
        f'{BASE_URL}/api/chat',
        json={'message': 'My budget is 2 crore', 'session_id': session_id},
        timeout=30
    )

    if response.status_code == 200:
        data = response.json()
        print(f"   ✅ Response: {data['reply'][:100]}...")

        context = check_context_in_db(session_id)
        budget = context.get('budget')

        if budget and '2 crore' in budget:
            print(f"   ✅ Budget saved to context: {budget}")
        else:
            print(f"   ❌ Budget NOT saved (context: {context.get('budget')})")
            print(f"   ⚠️  This means update_user_info was not called")

        print(f"   📊 Full context: {json.dumps(context, indent=6)}")
        print()
    else:
        print(f"   ❌ Failed: {response.status_code}")
        return False

    time.sleep(2)

    # Test 3: Provide location (should call update_user_info)
    print("3️⃣  Provide location (should call update_user_info)")
    print("   User: I prefer DHA Phase 6 Karachi")

    response = requests.post(
        f'{BASE_URL}/api/chat',
        json={'message': 'I prefer DHA Phase 6 Karachi', 'session_id': session_id},
        timeout=30
    )

    if response.status_code == 200:
        data = response.json()
        print(f"   ✅ Response: {data['reply'][:100]}...")

        context = check_context_in_db(session_id)
        location = context.get('location')
        budget = context.get('budget')

        if location and 'DHA' in location:
            print(f"   ✅ Location saved to context: {location}")
        else:
            print(f"   ❌ Location NOT saved (context: {context.get('location')})")
            print(f"   ⚠️  This means update_user_info was not called")

        if budget:
            print(f"   ✅ Budget still preserved: {budget}")
        else:
            print(f"   ❌ Budget was lost!")

        print(f"   📊 Full context: {json.dumps(context, indent=6)}")
        print()
    else:
        print(f"   ❌ Failed: {response.status_code}")
        return False

    # Summary
    print("=" * 70)
    print("📊 FINAL CONTEXT CHECK")
    print("=" * 70)

    final_context = check_context_in_db(session_id)

    print(f"\nSession ID: {session_id}")
    print(f"Budget: {final_context.get('budget')}")
    print(f"Location: {final_context.get('location')}")
    print(f"Property Type: {final_context.get('property_type')}")
    print(f"Timeline: {final_context.get('timeline')}")

    # Verify fix worked
    has_budget = final_context.get('budget') is not None
    has_location = final_context.get('location') is not None

    print("\n" + "=" * 70)
    if has_budget and has_location:
        print("✅ SUCCESS! Context updates are working correctly!")
        print("=" * 70)
        print("\nThe update_user_info tool is being called by Aria when")
        print("users provide budget, location, property_type, or timeline.")
        print("\nThis means:")
        print("  • Context is preserved across messages")
        print("  • Aria won't ask for the same information twice")
        print("  • Lead capture flow is smooth and natural")
        return True
    else:
        print("❌ ISSUE: Context updates not working as expected")
        print("=" * 70)
        print("\nPossible causes:")
        print("  • Aria is not calling update_user_info tool")
        print("  • Tool is not updating context correctly")
        print("  • Context is not being saved to database")
        print("\nCheck server logs for tool invocation messages.")
        return False

if __name__ == '__main__':
    try:
        # Check if server is running
        health = requests.get(f'{BASE_URL}/health', timeout=2)
        if health.status_code == 200:
            print("✅ Server is running\n")
            success = test_context_updates()
            sys.exit(0 if success else 1)
        else:
            print("❌ Server returned unexpected status")
            sys.exit(1)
    except requests.exceptions.ConnectionError:
        print("❌ Server is not running!")
        print("\nStart the server first:")
        print("  ./start_server.sh")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n⚠️  Test interrupted")
        sys.exit(0)
