#!/usr/bin/env python3
"""
Comprehensive Backend Testing Script
Tests all endpoints and chat conversation flow
"""
import requests
import json
import uuid
from datetime import datetime

BASE_URL = "http://localhost:8000"
session_id = str(uuid.uuid4())

def print_section(title):
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}\n")

def test_endpoint(method, endpoint, data=None, headers=None, description=""):
    """Test a single endpoint and print results"""
    url = f"{BASE_URL}{endpoint}"
    print(f"🔍 Testing: {method} {endpoint}")
    if description:
        print(f"   Description: {description}")

    try:
        if method == "GET":
            response = requests.get(url, headers=headers, timeout=10)
        elif method == "POST":
            response = requests.post(url, json=data, headers=headers, timeout=30)
        elif method == "PATCH":
            response = requests.patch(url, json=data, headers=headers, timeout=10)

        print(f"   Status: {response.status_code}")

        if response.status_code < 400:
            try:
                result = response.json()
                print(f"   ✅ SUCCESS")
                print(f"   Response: {json.dumps(result, indent=2)[:200]}...")
                return result
            except:
                print(f"   ✅ SUCCESS (non-JSON response)")
                return response.text
        else:
            print(f"   ❌ FAILED")
            print(f"   Error: {response.text[:200]}")
            return None

    except Exception as e:
        print(f"   ❌ ERROR: {str(e)}")
        return None

def main():
    print("\n" + "="*60)
    print("  LUXEHOMES BACKEND - COMPREHENSIVE TEST SUITE")
    print("  " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("="*60)

    # Test 1: Health Check
    print_section("1. HEALTH CHECK")
    test_endpoint("GET", "/health", description="Server health status")

    # Test 2: Root Endpoint
    print_section("2. ROOT ENDPOINT")
    test_endpoint("GET", "/", description="API root information")

    # Test 3: Properties Endpoints
    print_section("3. PROPERTIES ENDPOINTS")

    # Get all properties
    properties = test_endpoint("GET", "/api/properties", description="List all properties")

    # Get single property (if any exist)
    if properties and len(properties) > 0:
        property_id = properties[0]['id']
        test_endpoint("GET", f"/api/properties/{property_id}",
                     description=f"Get property details for ID {property_id}")
    else:
        print("   ⚠️  No properties found in database")

    # Test 4: Leads Endpoints
    print_section("4. LEADS ENDPOINTS")
    test_endpoint("GET", "/api/leads", description="List all leads")

    # Test 5: Chat Endpoint - Full Conversation Flow
    print_section("5. CHAT ENDPOINT - FULL CONVERSATION FLOW")
    print(f"   Session ID: {session_id}\n")

    conversation = [
        {
            "message": "Hi, I want to buy a house",
            "expected": "greeting, budget question"
        },
        {
            "message": "My budget is 2 crore",
            "expected": "location question"
        },
        {
            "message": "DHA Phase 6 Karachi",
            "expected": "property search, name question"
        },
        {
            "message": "My name is Ahmed Khan",
            "expected": "phone number question"
        },
        {
            "message": "0300-1234567",
            "expected": "email question"
        },
        {
            "message": "ahmed@example.com",
            "expected": "lead captured confirmation"
        }
    ]

    for i, turn in enumerate(conversation, 1):
        print(f"\n--- Turn {i} ---")
        print(f"User: {turn['message']}")
        print(f"Expected: {turn['expected']}")

        result = test_endpoint(
            "POST",
            "/api/chat",
            data={
                "message": turn['message'],
                "session_id": session_id,
                "referrer": "/",
                "viewed_ids": []
            },
            description=f"Chat turn {i}"
        )

        if result:
            print(f"Aria: {result.get('reply', 'No reply')[:150]}...")
            if result.get('lead_captured'):
                print(f"   🎉 LEAD CAPTURED!")

        print()

    # Test 6: Admin Endpoints (without auth - should fail)
    print_section("6. ADMIN ENDPOINTS (No Auth - Should Fail)")
    test_endpoint("GET", "/api/admin/dashboard",
                 description="Dashboard stats (requires auth)")

    # Test 7: Auth Endpoint
    print_section("7. AUTHENTICATION")
    # Auth endpoint expects form data, not JSON
    print(f"🔍 Testing: POST /api/auth/login")
    print(f"   Description: Admin login")
    try:
        response = requests.post(
            f"{BASE_URL}/api/auth/login",
            data={"username": "admin", "password": "admin123"},
            timeout=10
        )
        print(f"   Status: {response.status_code}")
        if response.status_code < 400:
            auth_result = response.json()
            print(f"   ✅ SUCCESS")
            print(f"   Response: {json.dumps(auth_result, indent=2)[:200]}...")
        else:
            print(f"   ❌ FAILED")
            print(f"   Error: {response.text[:200]}")
            auth_result = None
    except Exception as e:
        print(f"   ❌ ERROR: {str(e)}")
        auth_result = None

    if auth_result and 'access_token' in auth_result:
        token = auth_result['access_token']
        print(f"\n   🔑 Token obtained: {token[:20]}...")

        # Test admin endpoint with auth
        print_section("8. ADMIN ENDPOINTS (With Auth)")
        headers = {"Authorization": f"Bearer {token}"}
        test_endpoint("GET", "/api/admin/analytics",
                     headers=headers,
                     description="Dashboard analytics (authenticated)")
        test_endpoint("GET", "/api/admin/leads",
                     headers=headers,
                     description="Get all leads (authenticated)")

    # Test 9: Off-topic Message (Guardrail Test)
    print_section("9. GUARDRAIL TEST - Off-topic Message")
    test_endpoint(
        "POST",
        "/api/chat",
        data={
            "message": "What's the recipe for chocolate cake?",
            "session_id": str(uuid.uuid4())
        },
        description="Off-topic message (should be blocked)"
    )

    # Test 10: Agent Handoff Test
    print_section("10. AGENT HANDOFF TEST")

    handoff_tests = [
        {
            "message": "What are your office locations?",
            "expected_agent": "FAQ Agent"
        },
        {
            "message": "What is NOC in Pakistan?",
            "expected_agent": "Legal Agent"
        },
        {
            "message": "I want to schedule a viewing",
            "expected_agent": "Booking Agent"
        }
    ]

    for test in handoff_tests:
        print(f"\n--- Testing: {test['expected_agent']} ---")
        print(f"User: {test['message']}")

        result = test_endpoint(
            "POST",
            "/api/chat",
            data={
                "message": test['message'],
                "session_id": str(uuid.uuid4())
            },
            description=f"Handoff to {test['expected_agent']}"
        )

        if result:
            print(f"Agent: {result.get('reply', 'No reply')[:150]}...")

    # Final Summary
    print_section("TEST SUMMARY")
    print("✅ All endpoint tests completed!")
    print(f"📊 Check the results above for any failures")
    print(f"🔍 Server logs: /tmp/server.log")
    print(f"💾 Session ID used: {session_id}")
    print("\n" + "="*60 + "\n")

if __name__ == "__main__":
    main()
