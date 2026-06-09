# =============================================================================
# Chuanliang Supply Chain System — Development Seed Data
# =============================================================================

import asyncio
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from app.config import settings
from app.shared.security import hash_password
from app.auth.models import SystemUser


async def seed():
    engine = create_async_engine(settings.database_url, echo=True)
    async_session = async_sessionmaker(engine, class_=AsyncSession)

    async with async_session() as session:
        # Create admin user
        admin = SystemUser(
            user_no="USR000000000001",
            username="admin",
            password_hash=hash_password("admin123"),
            display_name="管理员",
            role_type="ADMIN",
            department="管理部",
            phone="13800000000",
            email="admin@chuanliang.com",
            is_active=True,
        )
        session.add(admin)

        # Create operator user
        operator = SystemUser(
            user_no="USR000000000002",
            username="operator",
            password_hash=hash_password("operator123"),
            display_name="操作员",
            role_type="OPERATOR",
            department="操作部",
            phone="13800000001",
            is_active=True,
        )
        session.add(operator)

        await session.commit()
        print("Seed data created successfully!")
        print("  Admin: admin / admin123")
        print("  Operator: operator / operator123")

    await engine.dispose()


if __name__ == "__main__":
    asyncio.run(seed())
