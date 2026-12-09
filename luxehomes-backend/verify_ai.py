import os
import asyncio
from config import settings
from agents import Agent, Runner

async def test_ai_connection():
    print(f"Testing AI Connection...")
    print(f"Provider: {settings.API_PROVIDER}")
    print(f"Model: {settings.active_model}")
    print(f"Base URL: {os.environ.get('OPENAI_BASE_URL', 'Default (OpenAI)')}")
    
    test_agent = Agent(
        name="Tester",
        instructions="You are a test agent. Respond with 'AI connection successful!'",
        model=settings.active_model
    )
    
    try:
        result = await Runner.run(test_agent, input="Hello, are you there?")
        print(f"Response: {result.final_output}")
    except Exception as e:
        print(f"❌ AI Connection Failed: {str(e)}")

if __name__ == "__main__":
    asyncio.run(test_ai_connection())
