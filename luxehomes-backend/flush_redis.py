import asyncio
import redis.asyncio as redis
from config import settings

async def flush_redis():
    print(f"Connecting to Redis at {settings.REDIS_URL}...")
    client = redis.from_url(settings.REDIS_URL)
    await client.flushall()
    print("Redis flushed successfully!")
    await client.close()

if __name__ == "__main__":
    asyncio.run(flush_redis())
