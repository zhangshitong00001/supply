# =============================================================================
# Chuanliang Supply Chain System — Redis Client
# =============================================================================

import asyncio
import logging
from typing import Optional
import redis.asyncio as aioredis
from redis.asyncio import Redis
from app.config import settings

logger = logging.getLogger(__name__)

# Global Redis client instance
_redis_client: Optional[Redis] = None
_redis_lock = asyncio.Lock()


async def get_redis() -> Redis:
    """Returns the initialized Redis client. Initializes on first call (thread-safe)."""
    global _redis_client
    if _redis_client is None:
        async with _redis_lock:
            # Double-check after acquiring lock
            if _redis_client is None:
                _redis_client = aioredis.from_url(
                    settings.redis_url,
                    encoding="utf-8",
                    decode_responses=True,
                    max_connections=settings.REDIS_MAX_CONNECTIONS,
                )
                # Verify connection
                await _redis_client.ping()
                logger.info("Redis connection established", extra={"host": settings.REDIS_HOST})
    return _redis_client


async def close_redis() -> None:
    """Close the Redis connection pool."""
    global _redis_client
    if _redis_client is not None:
        await _redis_client.close()
        _redis_client = None
        logger.info("Redis connection closed")


class RedisClient:
    """Singleton accessor for the Redis client. Use via dependency injection or direct import."""

    @staticmethod
    async def get() -> Redis:
        return await get_redis()
