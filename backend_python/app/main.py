# =============================================================================
# Chuanliang Supply Chain System — FastAPI Application Factory
# =============================================================================

import time
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.config import settings
from app.shared.db import engine
from app.shared.exception_handlers import register_exception_handlers
from app.shared.redis import get_redis, close_redis
from app.shared.structured_logging import configure_logging
from app.middleware import register_middleware


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application startup and shutdown lifecycle."""
    # Startup
    configure_logging()
    await get_redis()
    import logging
    logger = logging.getLogger(__name__)
    logger.info(
        f"{settings.APP_NAME} v{settings.APP_VERSION} starting",
        extra={"environment": settings.ENVIRONMENT},
    )
    yield
    # Shutdown
    await close_redis()
    await engine.dispose()
    logger.info(f"{settings.APP_NAME} shut down")


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    app = FastAPI(
        title=settings.APP_NAME,
        version=settings.APP_VERSION,
        description="川良供应链管理系统 API",
        docs_url="/docs" if settings.DEBUG else None,
        redoc_url="/redoc" if settings.DEBUG else None,
        root_path="/supply/api",
        lifespan=lifespan,
    )

    # Register middleware
    register_middleware(app)

    # Register exception handlers
    register_exception_handlers(app)

    # =====================================================================
    # Health check (public, no auth required)
    # =====================================================================
    @app.get("/api/v1/health", tags=["Health"])
    async def health_check():
        """System health check — verifies DB and Redis connectivity."""
        import logging
        logger = logging.getLogger(__name__)

        db_status = "UP"
        redis_status = "UP"

        try:
            from sqlalchemy import text
            from app.shared.db import async_session_factory
            async with async_session_factory() as session:
                await session.execute(text("SELECT 1"))
        except Exception:
            db_status = "DOWN"
            logger.error("Database health check failed")

        try:
            from app.shared.redis import get_redis
            redis = await get_redis()
            await redis.ping()
        except Exception:
            redis_status = "DOWN"
            logger.error("Redis health check failed")

        overall = "UP" if db_status == "UP" and redis_status == "UP" else "DEGRADED"
        return {
            "status": overall,
            "components": {
                "database": {"status": db_status},
                "redis": {"status": redis_status},
            },
            "timestamp": int(time.time() * 1000),
        }

    # =====================================================================
    # Mount domain routers
    # =====================================================================
    from app.auth.router import router as auth_router
    from app.customer.router import router as customer_router
    from app.inquiry.router import router as inquiry_router
    from app.operation.router import router as operation_router
    from app.finance.router import router as finance_router
    from app.notification.router import router as notification_router
    from app.document.router import router as document_router
    from app.analytics.router import router as analytics_router
    from app.integration.router import router as integration_router

    app.include_router(auth_router)
    app.include_router(customer_router)
    app.include_router(inquiry_router)
    app.include_router(operation_router)
    app.include_router(finance_router)
    app.include_router(notification_router)
    app.include_router(document_router)
    app.include_router(analytics_router)
    app.include_router(integration_router)

    return app


app = create_app()
