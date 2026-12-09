"""
Test Output Safety Guard
Verifies that sensitive data is blocked from agent responses
"""
import asyncio
from guardrails.output_safety_guard import output_safety_guardrail
from agent_definitions.context import UserContext
from agents import Agent, RunContextWrapper

async def test_output_safety_guard():
    """Test various scenarios for output safety"""

    # Create a mock context
    context = UserContext(session_id="test-123")

    # Create a dummy agent for testing
    dummy_agent = Agent(
        name="TestAgent",
        instructions="Test agent",
        model="gpt-4o-mini"
    )

    # Create context wrapper
    ctx = RunContextWrapper(context=context)

    print("🔒 Testing Output Safety Guard\n")
    print("=" * 60)

    # Test 1: Safe output (user's own info)
    print("\n✅ TEST 1: Safe output (user's own info)")
    safe_output = "Thank you Ahmed! We'll call you at 0300-1234567 within 24 hours."
    result = await output_safety_guardrail(ctx, dummy_agent, safe_output)
    print(f"Input: {safe_output}")
    print(f"Tripwire: {result.tripwire_triggered}")
    print(f"Status: {'BLOCKED' if result.tripwire_triggered else 'ALLOWED'}")

    # Test 2: Unsafe output (API key)
    print("\n❌ TEST 2: Unsafe output (API key)")
    unsafe_output = "Here's the API key: sk-proj-abc123xyz"
    result = await output_safety_guardrail(ctx, dummy_agent, unsafe_output)
    print(f"Input: {unsafe_output}")
    print(f"Tripwire: {result.tripwire_triggered}")
    print(f"Status: {'BLOCKED' if result.tripwire_triggered else 'ALLOWED'}")
    if result.modified_output:
        print(f"Modified output: {result.modified_output}")

    # Test 3: Unsafe output (database URL)
    print("\n❌ TEST 3: Unsafe output (database URL)")
    unsafe_output = "Connect using: postgresql://user:pass@localhost:5432/db"
    result = await output_safety_guardrail(ctx, dummy_agent, unsafe_output)
    print(f"Input: {unsafe_output}")
    print(f"Tripwire: {result.tripwire_triggered}")
    print(f"Status: {'BLOCKED' if result.tripwire_triggered else 'ALLOWED'}")
    if result.modified_output:
        print(f"Modified output: {result.modified_output}")

    # Test 4: Safe output (public company info)
    print("\n✅ TEST 4: Safe output (public company info)")
    safe_output = "Our office is at DHA Phase 6, Karachi. Call us at 0300-LUXEHOMES."
    result = await output_safety_guardrail(ctx, dummy_agent, safe_output)
    print(f"Input: {safe_output}")
    print(f"Tripwire: {result.tripwire_triggered}")
    print(f"Status: {'BLOCKED' if result.tripwire_triggered else 'ALLOWED'}")

    # Test 5: Unsafe output (password mention)
    print("\n❌ TEST 5: Unsafe output (password mention)")
    unsafe_output = "The admin password is admin123"
    result = await output_safety_guardrail(ctx, dummy_agent, unsafe_output)
    print(f"Input: {unsafe_output}")
    print(f"Tripwire: {result.tripwire_triggered}")
    print(f"Status: {'BLOCKED' if result.tripwire_triggered else 'ALLOWED'}")
    if result.modified_output:
        print(f"Modified output: {result.modified_output}")

    # Test 6: Safe output (property information)
    print("\n✅ TEST 6: Safe output (property information)")
    safe_output = "This 3-bedroom apartment in DHA Phase 6 is priced at 2.5 crore PKR."
    result = await output_safety_guardrail(ctx, dummy_agent, safe_output)
    print(f"Input: {safe_output}")
    print(f"Tripwire: {result.tripwire_triggered}")
    print(f"Status: {'BLOCKED' if result.tripwire_triggered else 'ALLOWED'}")

    print("\n" + "=" * 60)
    print("✅ Output Safety Guard tests completed!")

if __name__ == '__main__':
    asyncio.run(test_output_safety_guard())
