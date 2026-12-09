import redis.asyncio as redis
import json
import logging
from config import settings

logger = logging.getLogger(__name__)

class RedisCache:
    def __init__(self):
        self.redis_url = settings.REDIS_URL
        self._client = None

    async def get_client(self):
        if self._client is None:
            try:
                self._client = redis.from_url(
                    self.redis_url, 
                    encoding="utf-8", 
                    decode_responses=True,
                    socket_timeout=2.0,
                    socket_connect_timeout=2.0
                )
                # Test connection
                await self._client.ping()
                logger.info("✅ Redis connection established")
            except Exception as e:
                logger.error(f"❌ Failed to connect to Redis: {e}")
                self._client = None
        return self._client

    async def get(self, key: str):
        client = await self.get_client()
        if not client:
            return None
        
        try:
            data = await client.get(key)
            return json.loads(data) if data else None
        except Exception as e:
            logger.error(f"Redis GET error: {e}")
            return None

    async def set(self, key: str, value: any, expire: int = 3600):
        client = await self.get_client()
        if not client:
            return
        
        try:
            await client.set(key, json.dumps(value), ex=expire)
        except Exception as e:
            logger.error(f"Redis SET error: {e}")

cache = RedisCache()
