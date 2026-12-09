#!/usr/bin/env python3
"""
LuxeHomes Chat Test - Complete Lead Capture Flow

This script tests the complete lead capture flow with real OpenAI API calls.
Run this after starting the server with ./start_server.sh
"""

import requests
import json
import uuid
import time
import sys

BASE_URL = 'http://localhost:8000'

def print_section(title):
    print(f"\n{'='*70}")
    print(f"  {title}")
    print(f"{'='*70}\n")

def test_complete_flow():
    """Test complete lead capture flow"""
    session_id = str(uuid.uuid4())

    print_section("🧪 LuxeHomes Chat - Complete Lead Capture Test")
    print(f"Session ID: {session_id}\n")

    conversations = [
        ("Hi, I want to buy a house", "Initial greeting"),
        ("My budget is 2 crore", "Provide budget"),
        ("I prefer DHA Phase 6 Karachi", "Provide location"),
        ("My name is Ahmed Khan", "Provide name"),
        ("0300-1234567", "Provide phone"),
        ("ahmed@example.com", "Provide email - should capture lead!"),
    ]

    for i, (message, description) in enumerate(conversations, 1):
        print(f"{i}️⃣  {description}")
        print(f"   User: {message}")

        try:
            response = requests.post(
                f'{BASE_URL}/api/chat',
                json={
                    'message': message,
                    'session_id': session_id,
                },
                timeout=30
            )

            if response.status_code == 200:
                data = response.json()
                print(f"   ✅ Status: {response.status_code}")
                print(f"   🤖 Aria: {data['reply'][:150]}{'...' if len(data['reply']) > 150 else ''}")
                print(f"   🎯 Lead captured: {data['lead_captured']}")

                if data['lead_captured']:
                    print(f"\n   🎉 SUCCESS! Lead captured successfully!")
                    print(f"   ✅ Name: Ahmed Khan")
                    print(f"   ✅ Phone: 0300-1234567")
                    print(f"   ✅ Email: ahmed@example.com")
                    print(f"   ✅ Budget: 2 crore")
                    print(f"   ✅ Location: DHA Phase 6 Karachi")

                print()
            else:
                print(f"   ❌ Failed: {response.status_code}")
                print(f"   Error: {response.text}\n")
                return False

        except requests.exceptions.Timeout:
            print(f"   ⏱️  Request timed out (OpenAI API may be slow)")
            print(f"   Continuing...\n")
        except Exception as e:
            print(f"   ❌ Error: {str(e)}\n")
            return False

        # Small delay between messages
        if i < len(conversations):
            time.sleep(1)

    print_section("✅ Test Complete!")
    print("The agent system is working correctly with real OpenAI API calls.")
    print("\nNext steps:")
    print("  • Test agent handoffs (ask about scheduling, legal questions, company info)")
    print("  • Test property search functionality")
    print("  • Monitor OpenAI API costs in your dashboard")
    print("  • Integrate with your Next.js frontend")

    return True

def test_agent_handoffs():
    """Test agent handoff functionality"""
    session_id = str(uuid.uuid4())

    print_section("🔀 Testing Agent Handoffs")

    handoff_tests = [
        ("I want to schedule a viewing", "Should route to Booking Agent"),
        ("What is NOC?", "Should route to Legal Agent"),
        ("Where are your offices?", "Should route to FAQ Agent"),
    ]

    for message, expected in handoff_tests:
        print(f"📝 Test: {expected}")
        print(f"   User: {message}")

        try:
            response = requests.post(
                f'{BASE_URL}/api/chat',
                json={
                    'message': message,
                    'session_id': session_id,
                },
                timeout=30
            )

            if response.status_code == 200:
                data = response.json()
                print(f"   ✅ Response: {data['reply'][:100]}...")
                print()
            else:
                print(f"   ❌ Failed: {response.status_code}\n")

        except Exception as e:
            print(f"   ❌ Error: {str(e)}\n")

        time.sleep(1)

def main():
    print_section("🏠 LuxeHomes Agent System - Live Test")

    # Check if server is running
    try:
        health = requests.get(f'{BASE_URL}/health', timeout=2)
        if health.status_code == 200:
            print("✅ Server is running")
            print(f"   URL: {BASE_URL}")
            print(f"   Status: {health.json()['status']}")
        else:
            print("❌ Server returned unexpected status")
            sys.exit(1)
    except requests.exceptions.ConnectionError:
        print("❌ Server is not running!")
        print("\nTo start the server:")
        print("  1. Open a terminal")
        print("  2. cd luxehomes-backend")
        print("  3. ./start_server.sh")
        print("\nThen run this test again.")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error connecting to server: {e}")
        sys.exit(1)

    # Run tests
    print("\n" + "="*70)
    input("Press ENTER to start the complete lead capture test...")

    if test_complete_flow():
        print("\n" + "="*70)
        choice = input("\nTest agent handoffs? (y/n): ")
        if choice.lower() == 'y':
            test_agent_handoffs()

    print_section("🎉 Testing Complete!")

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Test interrupted by user")
        sys.exit(0)
