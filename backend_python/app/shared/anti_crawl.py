# =============================================================================
# Chuanliang Supply Chain System — Anti-Crawl Middleware
# =============================================================================
#
# Multi-layer bot detection and rate anomaly detection using Redis.
#
# Layers:
#   L1: IP blocklist check
#   L2: User-Agent blacklist
#   L3: Request header integrity
#   L4: Per-IP per-endpoint sliding window rate check
#   L5: Sequential access pattern detection (ID traversal)
#
# Scoring:
#   ≥ 50 → HTTP 429 + challenge
#   ≥ 80 → 1h temp block
#   ≥ 95 → permanent blocklist
#   Normal requests decay score by 1 per 60s
# =============================================================================

import re
import time
import json
import logging
from typing import Optional

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse

from app.shared.redis import get_redis
from app.config import settings

logger = logging.getLogger(__name__)

# ---- Constants ----

UA_BLACKLIST = [
    "scrapy", "curl/", "wget/", "python-requests",
    "Go-http-client", "Java/", "Apache-HttpClient",
    "fasthttp", "okhttp/", "HTTPie", "lwp-request",
    "python-urllib", "libwww-perl", "WinHttp",
]

CHALLENGE_THRESHOLD = 50
BLOCK_THRESHOLD = 80
PERMA_BLOCK_THRESHOLD = 95
DECAY_PER_REQUEST = 1
DECAY_INTERVAL = 60  # seconds between decay ticks
RATE_WINDOW_SECONDS = 60
RATE_WINDOW_THRESHOLD = 30  # max requests per endpoint per window
SEQUENTIAL_SCAN_THRESHOLD = 10  # consecutive sequential IDs trigger detection


class AntiCrawlMiddleware(BaseHTTPMiddleware):
    """Middleware that inspects every request for bot-like behavior."""

    async def dispatch(self, request: Request, call_next):
        if not settings.ANTI_CRAWL_ENABLED:
            return await call_next(request)

        client_ip = request.client.host if request.client else "unknown"

        try:
            redis = await get_redis()

            # ---- L1: IP blocklist ----
            if await self._is_blocked(redis, client_ip):
                logger.warning("Request blocked by IP reputation", extra={"ip": client_ip})
                return self._block_response()

            # ---- L2: UA detection ----
            ua = request.headers.get("User-Agent", "")
            if settings.ANTI_CRAWL_UA_CHECK and self._is_ua_blacklisted(ua):
                await self._add_violation(redis, client_ip, "BLACKLISTED_UA", score=30)
                return self._block_response()

            # ---- L3: Header integrity ----
            if not self._has_browser_headers(request):
                # Not a hard block, just increase suspicion
                await self._add_violation(redis, client_ip, "MISSING_HEADERS", score=5)

            # ---- L4: Rate fingerprint ----
            if await self._check_rate_anomaly(redis, client_ip, request.url.path):
                await self._add_violation(redis, client_ip, "RATE_ANOMALY", score=20)

            # ---- L5: Behavior analysis ----
            if settings.ANTI_CRAWL_BEHAVIOR_CHECK:
                await self._analyze_behavior(redis, client_ip, request)

            # ---- Decay on normal request ----
            await self._decay_score(redis, client_ip)

        except Exception as e:
            # If Redis is down, don't block legitimate traffic
            logger.error(f"Anti-crawl check failed (non-fatal): {e}")

        return await call_next(request)

    # ==================== Detection Methods ====================

    async def _is_blocked(self, redis, ip: str) -> bool:
        score = await redis.hget(f"ip_reputation:{ip}", "score")
        if score and int(score) >= BLOCK_THRESHOLD:
            blocked_until = await redis.hget(f"ip_reputation:{ip}", "blocked_until")
            if blocked_until and float(blocked_until) > time.time():
                return True
            # If temp block expired, allow again
            if blocked_until and float(blocked_until) <= time.time():
                await redis.hdel(f"ip_reputation:{ip}", "blocked_until")
        # Check permanent blocklist
        if await redis.sismember("ip_permablock", ip):
            return True
        return False

    def _is_ua_blacklisted(self, ua: str) -> bool:
        ua_lower = ua.lower()
        return any(bad in ua_lower for bad in UA_BLACKLIST)

    def _has_browser_headers(self, request: Request) -> bool:
        required = ["User-Agent", "Accept"]
        return all(h in request.headers for h in required)

    async def _check_rate_anomaly(self, redis, ip: str, path: str) -> bool:
        """Sliding window: count requests per IP per endpoint in 60s window."""
        key = f"crawl:{ip}:{self._normalize_path(path)}"
        count = await redis.incr(key)
        if count == 1:
            await redis.expire(key, RATE_WINDOW_SECONDS)
        return count > RATE_WINDOW_THRESHOLD

    async def _analyze_behavior(self, redis, ip: str, request: Request) -> None:
        """Detect sequential ID scanning patterns."""
        path = request.url.path

        # Match /resource/{id} patterns
        m = re.match(r"^/api/v1/([\w-]+)/(\d+)$", path)
        if m:
            resource = m.group(1)
            rid = int(m.group(2))
            key = f"behavior:{ip}:seq:{resource}"

            await redis.lpush(key, rid)
            await redis.ltrim(key, 0, 50)
            await redis.expire(key, 300)

            recent = await redis.lrange(key, 0, SEQUENTIAL_SCAN_THRESHOLD)
            if len(recent) >= SEQUENTIAL_SCAN_THRESHOLD:
                recent_nums = [int(x) for x in recent]
                if self._is_sequential(recent_nums):
                    await self._add_violation(redis, ip, "SEQUENTIAL_SCAN", score=25)

    def _is_sequential(self, nums: list[int]) -> bool:
        """Check if ≥80% of consecutive diffs are ±1 (traversal pattern)."""
        if len(nums) < 2:
            return False
        diffs = [nums[i + 1] - nums[i] for i in range(len(nums) - 1)]
        sequential = sum(1 for d in diffs if abs(d) == 1)
        return sequential / len(diffs) > 0.8

    # ==================== Scoring ====================

    async def _add_violation(self, redis, ip: str, reason: str, score: int) -> None:
        key = f"ip_reputation:{ip}"
        if not await redis.exists(key):
            await redis.hset(key, mapping={
                "score": 0, "violation_count": 0, "first_seen": str(time.time()),
            })
            await redis.expire(key, 86400)

        await redis.hincrby(key, "score", score)
        await redis.hincrby(key, "violation_count", 1)

        # Log violation
        await redis.lpush(f"violations:{ip}", json.dumps({
            "reason": reason, "score": score, "time": time.time(),
        }))
        await redis.ltrim(f"violations:{ip}", 0, 100)

        current_score = int(await redis.hget(key, "score") or 0)

        if current_score >= PERMA_BLOCK_THRESHOLD:
            await redis.sadd("ip_permablock", ip)
            logger.warning("IP permanently blocked", extra={"ip": ip, "score": current_score})
        elif current_score >= BLOCK_THRESHOLD:
            await redis.hset(key, "blocked_until", str(time.time() + 3600))
            logger.warning("IP temporarily blocked (1h)", extra={"ip": ip, "score": current_score})

    async def _decay_score(self, redis, ip: str) -> None:
        key = f"ip_reputation:{ip}"
        last_decay = await redis.hget(key, "last_decay")
        now = time.time()
        if last_decay and (now - float(last_decay)) >= DECAY_INTERVAL:
            current = int(await redis.hget(key, "score") or 0)
            if current > 0:
                await redis.hincrby(key, "score", -DECAY_PER_REQUEST)
            await redis.hset(key, "last_decay", str(now))

    # ==================== Helpers ====================

    @staticmethod
    def _normalize_path(path: str) -> str:
        """Normalize path by replacing numeric IDs with {id} for rate grouping."""
        return re.sub(r"/\d+", "/{id}", path)

    @staticmethod
    def _block_response() -> JSONResponse:
        return JSONResponse(
            status_code=403,
            content={
                "code": 403,
                "message": "访问被拒绝 (Access Denied)",
                "data": None,
                "timestamp": int(time.time() * 1000),
            },
        )
