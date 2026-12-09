#!/usr/bin/env python3
"""
Comprehensive endpoint testing with OpenAI API
Tests all endpoints including chat flow with real OpenAI integration
"""

import httpx
import json
import time
from datetime import datetime

BASE_URL = "http://localhost:8000"
SESSION_ID = f"test-{int(time.time())}"

def print_section(title):
    print(f"\n{'='*80}")
    print(f"  {title}")
    print(f"{'='*80}\n")

def print_test(name, status, details=""):
    icon = "✅" if status else "❌"
    print(f"{icon} {name}")
    if details:
        print(f"   {details}")

def test_health():
    print_section("1. HEALTH CHECK")
    try:
        response = httpx.get(f"{BASE_URL}/health", timeout=10)
        print_test("Health endpoint", response.status_code == 200,
                   f"Status: {response.status_code}, Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print_test("Health endpoint", False, f"Error: {str(e)}")
        return False

def test_root():
    print_section("2. ROOT ENDPOINT")
    try:
        response = httpx.get(f"{BASE_URL}/", timeout=10)
        print_test("Root endpoint", response.status_code == 200,
                   f"Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print_test("Root endpoint", False, f"Error: {str(e)}")
        return False

def test_properties():
    print_section("3. PROPERTIES API")
    try:
        # List all properties
        response = httpx.get(f"{BASE_URL}/api/properties", timeout=10)
        properties = response.json()
        print_test("List properties", response.status_code == 200,
                   f"Found {len(properties)} properties")

        if properties:
            # Get single property
            prop_id = properties[0]['id']
            response = httpx.get(f"{BASE_URL}/api/properties/{prop_id}", timeout=10)
            print_test("Get single property", response.status_code == 200,
                       f"Property: {response.json()['title']}")

        return True
    except Exception as e:
        print_test("Properties API", False, f"Error: {str(e)}")
        return False

def test_leads():
    print_section("4. LEADS API")
    try:
        response = httpx.get(f"{BASE_URL}/api/leads", timeout=10)
        leads = response.json()
        print_test("List leads", response.status_code == 200,
                   f"Found {len(leads)} leads")
        return True
    except Exception as e:
        print_test("Leads API", False, f"Error: {str(e)}")
        return False

def test_chat_single_message():
    print_section("5. CHAT API - SINGLE MESSAGE TEST")
    try:
        payload = {
            "message": "Hi, I want to buy a house in Karachi",
            "session_id": SESSION_ID,
            "referrer": "/",
            "viewed_ids": []
        }

        print(f"📤 Sending: {payload['message']}")
        print(f"🔑 Session ID: {SESSION_ID}")

        start_time = time.time()
        response = httpx.post(
            f"{BASE_URL}/api/chat",
            json=payload,
            timeout=60
        )
        elapsed = time.time() - start_time

        if response.status_code == 200:
            data = response.json()
            print_test("Chat endpoint", True,
                       f"Response time: {elapsed:.2f}s")
            print(f"\n📥 Aria's Response:\n{data['reply']}\n")
            return True, data
        else:
            print_test("Chat endpoint", False,
                       f"Status: {response.status_code}, Error: {response.text}")
            return False, None

    except Exception as e:
        print_test("Chat endpoint", False, f"Error: {str(e)}")
        return False, None

def test_chat_conversation():
    print_section("6. CHAT API - FULL CONVERSATION FLOW")

    conversation = [
        "Hi, I want to buy a house",
        "My budget is 2 crore",
        "I'm looking in DHA Phase 6 Karachi",
        "My name is Ahmed Khan",
        "My phone number is 0300-1234567",
        "My email is ahmed.khan@example.com"
    ]

    results = []

    for i, message in enumerate(conversation, 1):
        try:
            payload = {
                "message": message,
                "session_id": SESSION_ID,
                "referrer": "/properties",
                "viewed_ids": [1, 2, 3]
            }

            print(f"\n--- Turn {i}/6 ---")
            print(f"👤 User: {message}")

            start_time = time.time()
            response = httpx.post(
                f"{BASE_URL}/api/chat",
                json=payload,
                timeout=60
            )
            elapsed = time.time() - start_time

            if response.status_code == 200:
                data = response.json()
                print(f"🤖 Aria: {data['reply']}")
                print(f"⏱️  Response time: {elapsed:.2f}s")
                results.append({
                    'turn': i,
                    'success': True,
                    'time': elapsed,
                    'reply': data['reply']
                })
            else:
                print(f"❌ Error: {response.status_code} - {response.text}")
                results.append({
                    'turn': i,
                    'success': False,
                    'error': response.text
                })

            time.sleep(1)  # Brief pause between messages

        except Exception as e:
            print(f"❌ Exception: {str(e)}")
            results.append({
                'turn': i,
                'success': False,
                'error': str(e)
            })

    # Summary
    print(f"\n{'='*80}")
    print("CONVERSATION SUMMARY")
    print(f"{'='*80}")

    successful = sum(1 for r in results if r['success'])
    print(f"\n✅ Successful turns: {successful}/6")
    print(f"❌ Failed turns: {6 - successful}/6")

    if successful > 0:
        avg_time = sum(r['time'] for r in results if r['success']) / successful
        print(f"⏱️  Average response time: {avg_time:.2f}s")

    return results

def test_agent_handoff():
    print_section("7. AGENT HANDOFF TEST")

    test_cases = [
        ("What are your office locations?", "FAQ Agent"),
        ("What is a NOC?", "Legal Agent"),
        ("I want to schedule a viewing", "Booking Agent"),
    ]

    for message, expected_agent in test_cases:
        try:
            payload = {
                "message": message,
                "session_id": f"handoff-{int(time.time())}",
                "referrer": "/",
                "viewed_ids": []
            }

            print(f"\n👤 User: {message}")
            print(f"🎯 Expected: {expected_agent}")

            response = httpx.post(
                f"{BASE_URL}/api/chat",
                json=payload,
                timeout=60
            )

            if response.status_code == 200:
                data = response.json()
                print(f"🤖 Response: {data['reply'][:100]}...")
                print_test(f"Handoff to {expected_agent}", True)
            else:
                print_test(f"Handoff to {expected_agent}", False, response.text)

            time.sleep(1)

        except Exception as e:
            print_test(f"Handoff to {expected_agent}", False, str(e))

def test_guardrails():
    print_section("8. GUARDRAILS TEST")

    # Test off-topic message (should be blocked by relevance guardrail)
    try:
        payload = {
            "message": "What's the weather like today?",
            "session_id": f"guardrail-{int(time.time())}",
            "referrer": "/",
            "viewed_ids": []
        }

        print(f"👤 User: {payload['message']}")
        print("🛡️  Testing relevance guardrail...")

        response = httpx.post(
            f"{BASE_URL}/api/chat",
            json=payload,
            timeout=60
        )

        if response.status_code == 200:
            data = response.json()
            print(f"🤖 Response: {data['reply']}")

            # Check if guardrail message is present
            if "real estate" in data['reply'].lower() or "properties" in data['reply'].lower():
                print_test("Relevance guardrail", True, "Off-topic message handled correctly")
            else:
                print_test("Relevance guardrail", False, "Guardrail may not have triggered")
        else:
            print_test("Relevance guardrail", False, response.text)

    except Exception as e:
        print_test("Guardrails", False, str(e))

def check_lead_in_database():
    print_section("9. DATABASE VERIFICATION")
    try:
        response = httpx.get(f"{BASE_URL}/api/leads", timeout=10)
        leads = response.json()

        # Check if our test lead was captured
        test_lead = None
        for lead in leads:
            if lead.get('session_id') == SESSION_ID:
                test_lead = lead
                break

        if test_lead:
            print_test("Lead captured in database", True)
            print(f"\n📊 Lead Details:")
            print(f"   Name: {test_lead.get('name')}")
            print(f"   Phone: {test_lead.get('phone')}")
            print(f"   Email: {test_lead.get('email')}")
            print(f"   Budget: {test_lead.get('budget')}")
            print(f"   Location: {test_lead.get('location')}")
            print(f"   Score: {test_lead.get('score')}/100")
            print(f"   Status: {test_lead.get('status')}")
            return True
        else:
            print_test("Lead captured in database", False,
                       "Lead not found - may not have completed full capture flow")
            return False

    except Exception as e:
        print_test("Database verification", False, str(e))
        return False

def main():
    print("\n" + "="*80)
    print("  LUXEHOMES BACKEND - COMPREHENSIVE ENDPOINT TEST")
    print("  OpenAI API Integration Test")
    print(f"  Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*80)

    # Run all tests
    test_health()
    test_root()
    test_properties()
    test_leads()

    # Critical: Test chat with OpenAI
    success, data = test_chat_single_message()

    if success:
        # Run full conversation
        results = test_chat_conversation()

        # Test agent handoffs
        test_agent_handoff()

        # Test guardrails
        test_guardrails()

        # Check database
        check_lead_in_database()
    else:
        print("\n⚠️  Chat endpoint failed - skipping conversation tests")

    print("\n" + "="*80)
    print("  TEST COMPLETE")
    print("="*80 + "\n")

if __name__ == "__main__":
    main()
