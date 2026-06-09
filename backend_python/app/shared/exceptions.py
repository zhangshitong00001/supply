# =============================================================================
# Chuanliang Supply Chain System — Exception Hierarchy
# =============================================================================


class AppException(Exception):
    """Base application exception with HTTP status code."""

    def __init__(self, code: int = 400, message: str = "业务错误"):
        self.code = code
        self.message = message
        super().__init__(message)


class NotFoundException(AppException):
    """Resource not found (404)."""

    def __init__(self, resource: str = "资源", identifier: str | int = ""):
        super().__init__(code=404, message=f"{resource} 未找到: {identifier}")


class UnauthorizedException(AppException):
    """Authentication required (401)."""

    def __init__(self, message: str = "请先登录"):
        super().__init__(code=401, message=message)


class ForbiddenException(AppException):
    """Permission denied (403)."""

    def __init__(self, message: str = "无权执行此操作"):
        super().__init__(code=403, message=message)


class TokenBlacklistedException(AppException):
    """Token has been revoked (401)."""

    def __init__(self):
        super().__init__(code=401, message="令牌已被注销，请重新登录")


class SessionExpiredException(AppException):
    """Session expired in Redis (401)."""

    def __init__(self):
        super().__init__(code=401, message="会话已过期，请重新登录")


class RateLimitException(AppException):
    """Too many requests (429)."""

    def __init__(self, retry_after: int = 60):
        super().__init__(code=429, message=f"请求过于频繁，请 {retry_after} 秒后重试")
        self.retry_after = retry_after


class ValidationException(AppException):
    """Request validation failed (400)."""

    def __init__(self, message: str = "参数校验失败", errors: list | None = None):
        super().__init__(code=400, message=message)
        self.errors = errors or []


class DuplicateResourceException(AppException):
    """Resource already exists (409)."""

    def __init__(self, message: str = "资源已存在"):
        super().__init__(code=409, message=message)


class InvalidStateTransitionException(AppException):
    """Invalid status transition (400)."""

    def __init__(self, current: str, target: str):
        super().__init__(code=400, message=f"不允许从 '{current}' 转换到 '{target}'")


class BusinessLogicException(AppException):
    """General business rule violation (422)."""

    def __init__(self, message: str):
        super().__init__(code=422, message=message)


class AntiCrawlBlockException(AppException):
    """Blocked by anti-crawl middleware (403)."""

    def __init__(self, message: str = "访问被拒绝"):
        super().__init__(code=403, message=message)
