# =============================================================================
# Chuanliang Supply Chain System — Redis Session Manager
# =============================================================================
#
# Provides stateful session control on top of stateless JWT:
#   - Token blacklisting (logout, force-logout)
#   - Concurrent login limiting
#   - All-device logout on password change
#   - Suspicious IP detection
# =============================================================================

import json
import logging
from datetime import datetime, timezone
from dataclasses import dataclass, field

from app.shared.redis import get_redis
from app.shared.exceptions import TokenBlacklistedException, SessionExpiredException
from app.config import settings

logger = logging.getLogger(__name__)


@dataclass
class SessionData:
    """Data stored in Redis for each active session."""

    user_id: int
    username: str
    role: str
    login_ip: str
    device: str = "unknown"
    login_at: str = ""
    last_access: str = ""


class SessionManager:
    """Manages user sessions in Redis."""

    TOKEN_PREFIX = "token:"
    USER_SESSIONS_PREFIX = "user_sessions:"
    BLACKLIST_PREFIX = "blacklist:"

    # ---- Key builders ----

    @staticmethod
    def _token_key(jti: str) -> str:
        return f"{SessionManager.TOKEN_PREFIX}{jti}"

    @staticmethod
    def _user_sessions_key(user_id: int) -> str:
        return f"{SessionManager.USER_SESSIONS_PREFIX}{user_id}"

    @staticmethod
    def _blacklist_key(jti: str) -> str:
        return f"{SessionManager.BLACKLIST_PREFIX}{jti}"

    # ---- Create session on login ----

    async def create_session(
        self,
        user_id: int,
        username: str,
        role: str,
        login_ip: str,
        device: str = "web",
        access_ttl: int | None = None,
        max_sessions: int | None = None,
    ) -> str:
        """Create a new session. Returns the jti to embed in JWT."""
        if access_ttl is None:
            access_ttl = settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES * 60  # seconds
        if max_sessions is None:
            max_sessions = settings.MAX_CONCURRENT_SESSIONS

        jti = _generate_jti()
        redis = await get_redis()
        now = datetime.now(timezone.utc).isoformat()

        # Enforce max concurrent sessions
        user_sessions = await redis.smembers(self._user_sessions_key(user_id))
        if len(user_sessions) >= max_sessions:
            # Kick the oldest session
            oldest_jti = None
            oldest_time = None
            for sjti in user_sessions:
                data = await redis.get(self._token_key(sjti))
                if data:
                    sd = json.loads(data)
                    login_time = sd.get("login_at", "")
                    if oldest_time is None or login_time < oldest_time:
                        oldest_time = login_time
                        oldest_jti = sjti
            if oldest_jti:
                logger.info(
                    "Kicking oldest session (max concurrent)",
                    extra={"user_id": user_id, "oldest_jti": oldest_jti},
                )
                await self.revoke_session(user_id, oldest_jti)

        # Store session data
        session_data = {
            "user_id": user_id,
            "username": username,
            "role": role,
            "login_ip": login_ip,
            "device": device,
            "login_at": now,
            "last_access": now,
        }
        await redis.setex(self._token_key(jti), access_ttl, json.dumps(session_data))

        # Add to user's session set
        await redis.sadd(self._user_sessions_key(user_id), jti)
        await redis.expire(self._user_sessions_key(user_id), access_ttl)

        logger.info("Session created", extra={"user_id": user_id, "jti": jti})
        return jti

    # ---- Validate session on each request ----

    async def validate_session(self, jti: str, request_ip: str = "") -> SessionData:
        """Validate that a session is still active. Called on every authenticated request.

        Raises:
            TokenBlacklistedException: token has been revoked
            SessionExpiredException: session no longer exists in Redis
        """
        redis = await get_redis()

        # Check blacklist first
        if await redis.exists(self._blacklist_key(jti)):
            logger.warning("Token in blacklist", extra={"jti": jti})
            raise TokenBlacklistedException()

        # Check session data
        raw = await redis.get(self._token_key(jti))
        if raw is None:
            raise SessionExpiredException()

        data = json.loads(raw)

        # Optional IP check
        if settings.SESSION_IP_CHECK and request_ip:
            if data.get("login_ip") != request_ip:
                logger.warning(
                    "Session IP mismatch",
                    extra={
                        "jti": jti,
                        "login_ip": data.get("login_ip"),
                        "request_ip": request_ip,
                    },
                )

        # Update last access
        data["last_access"] = datetime.now(timezone.utc).isoformat()
        ttl = await redis.ttl(self._token_key(jti))
        if ttl > 0:
            await redis.setex(self._token_key(jti), ttl, json.dumps(data))

        return SessionData(**data)

    # ---- Revoke single session (logout) ----

    async def revoke_session(self, user_id: int, jti: str) -> None:
        """Revoke a single session (user logout, or kicked by concurrent limit)."""
        redis = await get_redis()
        ttl = await redis.ttl(self._token_key(jti))
        if ttl > 0:
            await redis.setex(self._blacklist_key(jti), ttl, "1")
        await redis.delete(self._token_key(jti))
        await redis.srem(self._user_sessions_key(user_id), jti)
        logger.info("Session revoked", extra={"user_id": user_id, "jti": jti})

    # ---- Revoke all sessions (force logout / password change) ----

    async def revoke_all_sessions(self, user_id: int) -> int:
        """Revoke ALL sessions for a user. Returns count of revoked sessions."""
        redis = await get_redis()
        all_jtis = await redis.smembers(self._user_sessions_key(user_id))
        count = 0
        for jti in all_jtis:
            ttl = await redis.ttl(self._token_key(jti))
            if ttl > 0:
                await redis.setex(self._blacklist_key(jti), ttl, "1")
            await redis.delete(self._token_key(jti))
            count += 1
        await redis.delete(self._user_sessions_key(user_id))
        logger.info("All sessions revoked", extra={"user_id": user_id, "count": count})
        return count

    # ---- Called after password change ----

    async def on_password_changed(self, user_id: int) -> None:
        """Force all devices to re-login after password change."""
        await self.revoke_all_sessions(user_id)

    # ---- Query active sessions ----

    async def get_active_sessions(self, user_id: int) -> list[dict]:
        """Get all active sessions for a user (admin usage)."""
        redis = await get_redis()
        jtis = await redis.smembers(self._user_sessions_key(user_id))
        sessions = []
        for jti in jtis:
            raw = await redis.get(self._token_key(jti))
            if raw:
                sessions.append(json.loads(raw))
        return sessions

    async def get_active_session_count(self, user_id: int) -> int:
        """Get the count of active sessions for a user."""
        redis = await get_redis()
        return await redis.scard(self._user_sessions_key(user_id))


def _generate_jti() -> str:
    import uuid
    return str(uuid.uuid4())
