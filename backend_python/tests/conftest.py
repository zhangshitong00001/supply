# =============================================================================
# Chuanliang Supply Chain System — Test Configuration
# =============================================================================

import pytest
import pytest_asyncio
from typing import AsyncGenerator

from urllib.parse import quote_plus

from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

from app.config import settings
from app.shared.base_model import Base


# Override settings for testing
settings.DB_NAME = "chuanliang_test"
settings.ANTI_CRAWL_ENABLED = False
settings.RATE_LIMIT_ENABLED = False
settings.DATA_MASK_ENABLED = False


# Construct test URL directly to avoid fragile string-replace and cached_property issues
TEST_DATABASE_URL = (
    f"postgresql+asyncpg://{quote_plus(settings.DB_USER)}:{quote_plus(settings.DB_PASSWORD)}"
    f"@{settings.DB_HOST}:{settings.DB_PORT}/chuanliang_test"
)


@pytest_asyncio.fixture(scope="session")
async def engine():
    """Create a test database engine. Skips if DB is unavailable."""
    test_engine = create_async_engine(TEST_DATABASE_URL, echo=False)
    try:
        async with test_engine.begin() as conn:
            from sqlalchemy import text
            await conn.execute(text("SELECT 1"))
    except Exception:
        await test_engine.dispose()
        pytest.skip("Test database not available")
        yield None
        return
    yield test_engine
    await test_engine.dispose()


@pytest_asyncio.fixture(scope="session")
async def setup_database(engine):
    """Create all tables before tests, drop after."""
    if engine is None:
        yield
        return
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest_asyncio.fixture
async def db_session(engine) -> AsyncGenerator[AsyncSession, None]:
    """Provide a transaction-isolated DB session (rolls back after each test)."""
    if engine is None:
        pytest.skip("Test database not available")
    async_session = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
    async with async_session() as session:
        async with session.begin():
            yield session
            await session.rollback()


@pytest_asyncio.fixture
async def client() -> AsyncGenerator[AsyncClient, None]:
    """Provide an async HTTP test client for the FastAPI app."""
    from app.main import app
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://testserver") as ac:
        yield ac


@pytest.fixture
def admin_auth_headers() -> dict:
    """Return Authorization headers for an admin user."""
    return {"Authorization": "Bearer test-admin-token"}


@pytest.fixture
def operator_auth_headers() -> dict:
    """Return Authorization headers for an operator user."""
    return {"Authorization": "Bearer test-operator-token"}
