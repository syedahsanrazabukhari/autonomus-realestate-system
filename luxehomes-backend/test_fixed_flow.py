#!/usr/bin/env python3
"""
Test the fixed lead capture flow with enhanced logging
"""

import httpx
import time
import json

BASE_URL = "http://localhost:8000"
SESSION_ID = f"fixed-test-{int(time.time())}"

def print_header(text):
    print(f"\n{'='*80}")
    print(f"  {text}")
    print(f"{'='*80}\n")

def send_message(message, turn_num):
    """Send a message and display the response"""
    print(f"\n--- Turn {turn_num} ---")
    print(f"👤 User: {message}")

    payload = {
        "message": message,
        "session_id": SESSION_ID,
        "referrer": "/properties",
        "viewed_ids": [1, 2, 3]
    }

    start = time.time()
    try:
        response = httpx.post(
            f"{BASE_URL}/api/chat",
            json=payload,
            timeout=60
        )
        elapsed = time.time() - start

        if response.status_code == 200:
            data = response.json()
            print(f"🤖 Aria: {data['reply']}")
            print(f"⏱️  Time: {elapsed:.2f}s")
            print(f"📊 Lead captured: {data.get('lead_captured', False)}")
            return True, data
        else:
            print(f"❌ Error {response.status_code}: {response.text}")
            return False, None

    except httpx.TimeoutException:
        elapsed = time.time() - start
        print(f"❌ Timeout after {elapsed:.2f}s")
        return False, None
    except Exception as e:
        print(f"❌ Exception: {str(e)}")
        return False, None

def check_database():
    """Check if lead was saved to database"""
    print_header("DATABASE VERIFICATION")

    try:
        response = httpx.get(f"{BASE_URL}/api/leads", timeout=10)
        leads = response.json()

        # Find our test lead
        test_lead = None
        for lead in leads:
            if lead.get('session_id') == SESSION_ID:
                test_lead = lead
                break

        if test_lead:
            print("✅ LEAD FOUND IN DATABASE!")
            print(f"\n📊 Lead Details:")
            print(f"   ID: {test_lead.get('id')}")
            print(f"   Name: {test_lead.get('name')}")
            print(f"   Phone: {test_lead.get('phone')}")
            print(f"   Email: {test_lead.get('email')}")
            print(f"   Budget: {test_lead.get('budget')}")
            print(f"   Location: {test_lead.get('location')}")
            print(f"   Property Type: {test_lead.get('property_type')}")
            print(f"   Timeline: {test_lead.get('timeline')}")
            print(f"   Score: {test_lead.get('score')}/100")
            print(f"   Status: {test_lead.get('status')}")
            print(f"   Source: {test_lead.get('source')}")
            return True
        else:
            print("❌ Lead not found in database")
            print(f"   Session ID searched: {SESSION_ID}")
            print(f"   Total leads in DB: {len(leads)}")
            return False

    except Exception as e:
        print(f"❌ Database check failed: {str(e)}")
        return False

def main():
    print_header("LUXEHOMES - FIXED LEAD CAPTURE FLOW TEST")
    print(f"Session ID: {SESSION_ID}")
    print(f"Testing with OpenAI API")

    # Complete conversation flow
    conversation = [
        ("Hi, I want to buy a house", 1),
        ("My budget is 2 crore", 2),
        ("I'm looking in DHA Phase 6 Karachi", 3),
        ("I want an apartment", 4),
        ("My name is Ahmed Khan", 5),
        ("My phone number is 0300-1234567", 6),
        ("My email is ahmed.khan@example.com", 7),
    ]

    results = []

    for message, turn in conversation:
        success, data = send_message(message, turn)
        results.append({
            'turn': turn,
            'success': success,
            'message': message,
            'lead_captured': data.get('lead_captured', False) if data else False
        })

        # If lead was captured, we're done!
        if data and data.get('lead_captured'):
            print("\n🎉 LEAD CAPTURE DETECTED!")
            break

        # Brief pause between messages
        time.sleep(2)

    # Summary
    print_header("TEST SUMMARY")

    successful = sum(1 for r in results if r['success'])
    print(f"✅ Successful turns: {successful}/{len(results)}")
    print(f"❌ Failed turns: {len(results) - successful}/{len(results)}")

    lead_captured_in_flow = any(r['lead_captured'] for r in results)
    print(f"\n📊 Lead captured during flow: {'✅ YES' if lead_captured_in_flow else '❌ NO'}")

    # Check database
    time.sleep(2)  # Give DB a moment to commit
    lead_in_db = check_database()

    # Final verdict
    print_header("FINAL VERDICT")

    if successful == len(results) and lead_in_db:
        print("✅ ALL TESTS PASSED!")
        print("   - All conversation turns successful")
        print("   - Lead captured and saved to database")
        print("   - Context persistence working")
        print("\n🎉 System is fully functional!")
    elif successful == len(results) and not lead_in_db:
        print("⚠️  PARTIAL SUCCESS")
        print("   - All conversation turns successful")
        print("   - But lead not saved to database")
        print("   - Check if save_lead tool was called (see server logs)")
    else:
        print("❌ TESTS FAILED")
        print(f"   - Only {successful}/{len(results)} turns successful")
        print("   - Lead capture incomplete")

    print("\n💡 Check server.log for detailed agent logs")
    print(f"   grep '{SESSION_ID}' server.log")

if __name__ == "__main__":
    main()
