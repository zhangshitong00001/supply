# =============================================================================
# Chuanliang Supply Chain System — Integration Models
# =============================================================================

from datetime import datetime
from sqlalchemy import BigInteger, String, Text, Boolean, Integer, DateTime
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.shared.base_model import Base, TimestampMixin


class ExternalSystemConfig(TimestampMixin, Base):
    __tablename__ = "external_system_config"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    system_code: Mapped[str] = mapped_column(String(32), unique=True, nullable=False)
    system_name: Mapped[str | None] = mapped_column(String(128))
    api_base_url: Mapped[str | None] = mapped_column(Text)
    api_key: Mapped[str | None] = mapped_column(Text)
    api_secret: Mapped[str | None] = mapped_column(Text)
    webhook_url: Mapped[str | None] = mapped_column(Text)
    is_enabled: Mapped[bool] = mapped_column(Boolean, default=False)
    config_data: Mapped[dict | None] = mapped_column(JSONB)


class IntegrationSyncLog(TimestampMixin, Base):
    __tablename__ = "integration_sync_log"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    system_code: Mapped[str | None] = mapped_column(String(32))
    sync_type: Mapped[str | None] = mapped_column(String(64))
    business_no: Mapped[str | None] = mapped_column(String(32))
    request_data: Mapped[dict | None] = mapped_column(JSONB)
    response_data: Mapped[dict | None] = mapped_column(JSONB)
    status: Mapped[str | None] = mapped_column(String(32))
    error_message: Mapped[str | None] = mapped_column(Text)
    retry_count: Mapped[int] = mapped_column(Integer, default=0)
    synced_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class AICollectedData(TimestampMixin, Base):
    __tablename__ = "ai_collected_data"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    data_type: Mapped[str | None] = mapped_column(String(32), comment="FREIGHT_RATE/SHIPPING_SCHEDULE/EXCHANGE_RATE")
    data_content: Mapped[dict | None] = mapped_column(JSONB)
    source: Mapped[str | None] = mapped_column(String(128))
    effective_date: Mapped[str | None] = mapped_column(String(32))
    expiry_date: Mapped[str | None] = mapped_column(String(32))
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
