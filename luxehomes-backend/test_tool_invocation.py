"""
Test to verify update_user_info tool is being called
"""
import asyncio
from agents import Runner
from agent_definitions.aria_agent import aria_agent
from agent_definitions.context import UserContext

async def test_tool_invocation():
    """Test if update_user_info tool gets called"""

    print("\n" + "="*60)
    print("TESTING update_user_info TOOL INVOCATION")
    print("="*60 + "\n")

    # Create context
    context = UserContext(session_id="test-123")

    print("Initial context:")
    print(f"  Name: {context.collected_name}")
    print(f"  Phone: {context.collected_phone}")
    print(f"  Email: {context.collected_email}")
    print(f"  Budget: {context.budget}")

    # Test 1: Provide name
    print("\n" + "-"*60)
    print("TEST 1: User provides name")
    print("-"*60)
    result = await Runner.run(
        aria_agent,
        "My name is Ahmed Khan",
        context=context
    )
    print(f"Agent response: {result.final_output[:100]}...")
    print(f"\nContext after:")
    print(f"  Name: {context.collected_name}")
    print(f"  Phone: {context.collected_phone}")
    print(f"  Email: {context.collected_email}")

    # Test 2: Provide phone
    print("\n" + "-"*60)
    print("TEST 2: User provides phone")
    print("-"*60)
    result = await Runner.run(
        aria_agent,
        "My phone is 0300-1234567",
        context=context
    )
    print(f"Agent response: {result.final_output[:100]}...")
    print(f"\nContext after:")
    print(f"  Name: {context.collected_name}")
    print(f"  Phone: {context.collected_phone}")
    print(f"  Email: {context.collected_email}")

    # Test 3: Provide email
    print("\n" + "-"*60)
    print("TEST 3: User provides email")
    print("-"*60)
    result = await Runner.run(
        aria_agent,
        "My email is ahmed@example.com",
        context=context
    )
    print(f"Agent response: {result.final_output[:100]}...")
    print(f"\nContext after:")
    print(f"  Name: {context.collected_name}")
    print(f"  Phone: {context.collected_phone}")
    print(f"  Email: {context.collected_email}")

    # Check if all three are collected
    print("\n" + "="*60)
    all_collected = bool(context.collected_name and context.collected_phone and context.collected_email)
    if all_collected:
        print("✅ SUCCESS: All contact info collected!")
    else:
        print("❌ FAILURE: Contact info not collected properly")
        print(f"   Missing: ", end="")
        missing = []
        if not context.collected_name:
            missing.append("name")
        if not context.collected_phone:
            missing.append("phone")
        if not context.collected_email:
            missing.append("email")
        print(", ".join(missing))
    print("="*60 + "\n")

if __name__ == '__main__':
    asyncio.run(test_tool_invocation())
