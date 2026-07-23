import json
import logging
from typing import Optional
import redis
from src.config import settings

logger = logging.getLogger(__name__)

class RedisCache:
    def __init__(self):
        try:
            self.client = redis.Redis(
                host=settings.REDIS_HOST,
                port=settings.REDIS_PORT,
                decode_responses=True,
                socket_timeout=1.0
            )
            self.client.ping()
            self.is_connected = True
            print("⚡ Redis Cache Connected Successfully!")
        except Exception as e:
            print(f"⚠️ Redis Connection Failed: {e}. Falling back to non-cached execution.")
            self.is_connected = False

    def get_query(self, question: str) -> Optional[str]:
        if not self.is_connected:
            return None
        try:
            key = f"rag_query:{question.strip().lower()}"
            return self.client.get(key)
        except Exception as e:
            logger.error(f"Redis GET Error: {e}")
            return None

    def set_query(self, question: str, answer: str):
        if not self.is_connected:
            return
        try:
            key = f"rag_query:{question.strip().lower()}"
            self.client.setex(key, settings.REDIS_TTL, answer)
        except Exception as e:
            logger.error(f"Redis SET Error: {e}")

redis_cache = RedisCache()