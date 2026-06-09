# =============================================================================
# Chuanliang Supply Chain System — Shared Exception Tests
# =============================================================================

import pytest
from app.shared.exceptions import (
    AppException,
    NotFoundException,
    UnauthorizedException,
    ForbiddenException,
    TokenBlacklistedException,
    SessionExpiredException,
    RateLimitException,
    ValidationException,
    DuplicateResourceException,
    InvalidStateTransitionException,
    BusinessLogicException,
    AntiCrawlBlockException,
)


class TestAppException:
    def test_base_exception_defaults(self):
        exc = AppException()
        assert exc.code == 400
        assert exc.message == "业务错误"

    def test_base_exception_custom(self):
        exc = AppException(code=500, message="Custom error")
        assert exc.code == 500
        assert exc.message == "Custom error"

    def test_is_exception(self):
        exc = AppException()
        assert isinstance(exc, Exception)


class TestNotFoundException:
    def test_default_message(self):
        exc = NotFoundException("用户", 1)
        assert exc.code == 404
        assert "用户" in exc.message
        assert "1" in exc.message

    def test_with_string_identifier(self):
        exc = NotFoundException("客户", "CUS123")
        assert exc.code == 404
        assert "CUS123" in exc.message


class TestUnauthorizedException:
    def test_default_message(self):
        exc = UnauthorizedException()
        assert exc.code == 401
        assert exc.message == "请先登录"

    def test_custom_message(self):
        exc = UnauthorizedException("令牌无效")
        assert exc.code == 401
        assert exc.message == "令牌无效"


class TestForbiddenException:
    def test_default(self):
        exc = ForbiddenException()
        assert exc.code == 403


class TestTokenBlacklistedException:
    def test_token_blacklisted(self):
        exc = TokenBlacklistedException()
        assert exc.code == 401
        assert "注销" in exc.message


class TestSessionExpiredException:
    def test_session_expired(self):
        exc = SessionExpiredException()
        assert exc.code == 401
        assert "过期" in exc.message


class TestRateLimitException:
    def test_rate_limit(self):
        exc = RateLimitException(30)
        assert exc.code == 429
        assert exc.retry_after == 30
        assert "30" in exc.message


class TestInvalidStateTransition:
    def test_invalid_transition(self):
        exc = InvalidStateTransitionException("CREATED", "COMPLETED")
        assert exc.code == 400
        assert "CREATED" in exc.message
        assert "COMPLETED" in exc.message


class TestBusinessLogicException:
    def test_business_logic(self):
        exc = BusinessLogicException("金额不能超过限额")
        assert exc.code == 422
        assert "金额" in exc.message


class TestAntiCrawlBlockException:
    def test_anti_crawl(self):
        exc = AntiCrawlBlockException()
        assert exc.code == 403
        assert "拒绝" in exc.message
