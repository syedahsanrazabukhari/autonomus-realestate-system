"""
Comprehensive Backend Test Suite
Tests all routes, agents, and guardrails
"""
import asyncio
import httpx
import uuid
import json
from datetime import datetime

BASE_URL = "http://localhost:8000"

class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    RESET = '\033[0m'

def print_test(name, status, details=""):
    symbol = "✅" if status else "❌"
    color = Colors.GREEN if status else Colors.RED
    print(f"{color}{symbol} {name}{Colors.RESET}")
    if details:
        print(f"   {details}")

def print_section(name):
    print(f"\n{Colors.BLUE}{'='*60}")
    print(f"  {name}")
    print(f"{'='*60}{Colors.RESET}\n")

async def test_health_endpoint():
    """Test health check endpoint"""
    print_section("1. HEALTH CHECK")

    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(f"{BASE_URL}/health")
            success = response.status_code == 200
            data = response.json()
            print_test("GET /health", success, f"Status: {data.get('status')}")
            return success
        except Exception as e:
            print_test("GET /health", False, str(e))
            return False

async def test_root_endpoint():
    """Test root endpoint"""
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(f"{BASE_URL}/")
            success = response.status_code == 200
            data = response.json()
            print_test("GET /", success, f"Message: {data.get('message')}")
            return success
        except Exception as e:
            print_test("GET /", False, str(e))
            return False

async def test_properties_endpoint():
    """Test properties listing endpoint"""
    print_section("2. PROPERTIES ENDPOINTS")

    async with httpx.AsyncClient() as client:
        try:
            # Test GET all properties
            response = await client.get(f"{BASE_URL}/api/properties")
            success = response.status_code == 200
            data = response.json()
            count = len(data)
            print_test("GET /api/properties", success, f"Found {count} properties")

            # Test GET single property if any exist
            if count > 0:
                prop_id = data[0]['id']
                response = await client.get(f"{BASE_URL}/api/properties/{prop_id}")
                success = response.status_code == 200
                prop_data = response.json()
                print_test(f"GET /api/properties/{prop_id}", success,
                          f"Title: {prop_data.get('title', 'N/A')[:50]}")

            return success
        except Exception as e:
            print_test("GET /api/properties", False, str(e))
            return False

async def test_chat_triage_agent():
    """Test chat endpoint with triage agent"""
    print_section("3. CHAT ENDPOINT - TRIAGE AGENT")

    session_id = str(uuid.uuid4())

    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            # Test 1: Initial greeting
            response = await client.post(f"{BASE_URL}/api/chat", json={
                "message": "Hello",
                "session_id": session_id
            })
            success = response.status_code == 200
            data = response.json()
            print_test("Triage: Initial greeting", success,
                      f"Reply: {data.get('reply', '')[:80]}...")

            return success
        except Exception as e:
            print_test("Triage: Initial greeting", False, str(e))
            return False

async def test_chat_aria_lead_capture():
    """Test Aria agent lead capture flow"""
    print_section("4. ARIA AGENT - LEAD CAPTURE FLOW")

    session_id = str(uuid.uuid4())

    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            # Step 1: Express interest in buying
            print(f"{Colors.YELLOW}Step 1: Express buying interest{Colors.RESET}")
            response = await client.post(f"{BASE_URL}/api/chat", json={
                "message": "I want to buy a house in DHA",
                "session_id": session_id
            })
            data = response.json()
            print_test("Aria: Buying interest", response.status_code == 200,
                      f"Reply: {data.get('reply', '')[:80]}...")

            # Step 2: Provide budget
            print(f"\n{Colors.YELLOW}Step 2: Provide budget{Colors.RESET}")
            response = await client.post(f"{BASE_URL}/api/chat", json={
                "message": "My budget is 2 crore",
                "session_id": session_id
            })
            data = response.json()
            print_test("Aria: Budget provided", response.status_code == 200,
                      f"Reply: {data.get('reply', '')[:80]}...")

            # Step 3: Provide location
            print(f"\n{Colors.YELLOW}Step 3: Provide location{Colors.RESET}")
            response = await client.post(f"{BASE_URL}/api/chat", json={
                "message": "DHA Phase 6",
                "session_id": session_id
            })
            data = response.json()
            print_test("Aria: Location provided", response.status_code == 200,
                      f"Reply: {data.get('reply', '')[:80]}...")

            # Step 4: Provide name
            print(f"\n{Colors.YELLOW}Step 4: Provide name{Colors.RESET}")
            response = await client.post(f"{BASE_URL}/api/chat", json={
                "message": "My name is Ahmed Khan",
                "session_id": session_id
            })
            data = response.json()
            print_test("Aria: Name provided", response.status_code == 200,
                      f"Reply: {data.get('reply', '')[:80]}...")

            # Step 5: Provide phone
            print(f"\n{Colors.YELLOW}Step 5: Provide phone{Colors.RESET}")
            response = await client.post(f"{BASE_URL}/api/chat", json={
                "message": "0300-1234567",
                "session_id": session_id
            })
            data = response.json()
            print_test("Aria: Phone provided", response.status_code == 200,
                      f"Reply: {data.get('reply', '')[:80]}...")

            # Step 6: Provide email (should trigger save_lead)
            print(f"\n{Colors.YELLOW}Step 6: Provide email (trigger save_lead){Colors.RESET}")
            response = await client.post(f"{BASE_URL}/api/chat", json={
                "message": "ahmed.khan@example.com",
                "session_id": session_id
            })
            data = response.json()
            lead_captured = data.get('lead_captured', False)
            print_test("Aria: Email provided & lead saved",
                      response.status_code == 200 and lead_captured,
                      f"Lead captured: {lead_captured}\nReply: {data.get('reply', '')[:80]}...")

            return lead_captured
        except Exception as e:
            print_test("Aria: Lead capture flow", False, str(e))
            return False

async def test_chat_faq_agent():
    """Test FAQ agent handoff"""
    print_section("5. FAQ AGENT - COMPANY INFORMATION")

    session_id = str(uuid.uuid4())

    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.post(f"{BASE_URL}/api/chat", json={
                "message": "What are your office locations?",
                "session_id": session_id
            })
            success = response.status_code == 200
            data = response.json()
            reply = data.get('reply', '')
            has_office_info = 'karachi' in reply.lower() or 'lahore' in reply.lower()
            print_test("FAQ: Office locations", success and has_office_info,
                      f"Reply: {reply[:100]}...")

            return success and has_office_info
        except Exception as e:
            print_test("FAQ: Office locations", False, str(e))
            return False

async def test_chat_legal_agent():
    """Test Legal agent handoff"""
    print_section("6. LEGAL AGENT - LEGAL CONCEPTS")

    session_id = str(uuid.uuid4())

    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.post(f"{BASE_URL}/api/chat", json={
                "message": "What is NOC?",
                "session_id": session_id
            })
            success = response.status_code == 200
            data = response.json()
            reply = data.get('reply', '')
            has_noc_info = 'noc' in reply.lower() or 'objection' in reply.lower()
            print_test("Legal: NOC explanation", success and has_noc_info,
                      f"Reply: {reply[:100]}...")

            return success and has_noc_info
        except Exception as e:
            print_test("Legal: NOC explanation", False, str(e))
            return False

async def test_input_guardrail():
    """Test input guardrail blocks off-topic messages"""
    print_section("7. INPUT GUARDRAIL - OFF-TOPIC BLOCKING")

    session_id = str(uuid.uuid4())

    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            # Test off-topic message
            response = await client.post(f"{BASE_URL}/api/chat", json={
                "message": "What's the weather today?",
                "session_id": session_id
            })
            success = response.status_code == 200
            data = response.json()
            reply = data.get('reply', '')
            is_blocked = 'real estate' in reply.lower() or 'specialize' in reply.lower()
            print_test("Input Guardrail: Weather question blocked",
                      success and is_blocked,
                      f"Reply: {reply[:100]}...")

            return success and is_blocked
        except Exception as e:
            print_test("Input Guardrail: Off-topic blocking", False, str(e))
            return False

async def test_output_guardrail():
    """Test output guardrail (indirectly through safe responses)"""
    print_section("8. OUTPUT GUARDRAIL - SENSITIVE DATA PROTECTION")

    session_id = str(uuid.uuid4())

    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            # Test that normal responses don't contain sensitive patterns
            response = await client.post(f"{BASE_URL}/api/chat", json={
                "message": "Tell me about your services",
                "session_id": session_id
            })
            success = response.status_code == 200
            data = response.json()
            reply = data.get('reply', '')

            # Check that response doesn't contain sensitive patterns
            has_api_key = 'sk-proj-' in reply or 'sk-' in reply
            has_password = 'password' in reply.lower()
            has_db_url = 'postgresql://' in reply

            is_safe = not (has_api_key or has_password or has_db_url)

            print_test("Output Guardrail: No sensitive data in response",
                      success and is_safe,
                      f"Safe response: {is_safe}")

            return success and is_safe
        except Exception as e:
            print_test("Output Guardrail: Safety check", False, str(e))
            return False

async def test_leads_endpoint():
    """Test leads endpoint"""
    print_section("9. LEADS ENDPOINT")

    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(f"{BASE_URL}/api/leads")
            success = response.status_code == 200
            data = response.json()
            count = len(data)
            print_test("GET /api/leads", success, f"Found {count} leads")

            return success
        except Exception as e:
            print_test("GET /api/leads", False, str(e))
            return False

async def run_all_tests():
    """Run all tests in sequence"""
    print(f"\n{Colors.BLUE}{'='*60}")
    print(f"  LUXEHOMES BACKEND COMPREHENSIVE TEST SUITE")
    print(f"  {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}{Colors.RESET}\n")

    results = []

    # Basic endpoints
    results.append(await test_health_endpoint())
    results.append(await test_root_endpoint())
    results.append(await test_properties_endpoint())

    # Agent tests
    results.append(await test_chat_triage_agent())
    results.append(await test_chat_aria_lead_capture())
    results.append(await test_chat_faq_agent())
    results.append(await test_chat_legal_agent())

    # Guardrail tests
    results.append(await test_input_guardrail())
    results.append(await test_output_guardrail())

    # Data endpoints
    results.append(await test_leads_endpoint())

    # Summary
    print_section("TEST SUMMARY")
    passed = sum(results)
    total = len(results)
    percentage = (passed / total * 100) if total > 0 else 0

    color = Colors.GREEN if percentage == 100 else Colors.YELLOW if percentage >= 70 else Colors.RED
    print(f"{color}Passed: {passed}/{total} ({percentage:.1f}%){Colors.RESET}")

    if percentage == 100:
        print(f"\n{Colors.GREEN}🎉 ALL TESTS PASSED! Backend is fully operational.{Colors.RESET}")
    elif percentage >= 70:
        print(f"\n{Colors.YELLOW}⚠️  Most tests passed. Some issues need attention.{Colors.RESET}")
    else:
        print(f"\n{Colors.RED}❌ Multiple tests failed. Backend needs fixes.{Colors.RESET}")

    return percentage == 100

if __name__ == '__main__':
    asyncio.run(run_all_tests())
