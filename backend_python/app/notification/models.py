# =============================================================================
# Chuanliang Supply Chain System — Notification Models
# =============================================================================

from datetime import datetime
from sqlalchemy import BigInteger, String, Text, Boolean, Integer, DateTime
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.shared.base_model import BaseModel, Base, TimestampMixin


class Notification(TimestampMixin, Base):
    __tablename__ = "notification"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    recipient_id: Mapped[int | None] = mapped_column(BigInteger, index=True, comment="接收人ID(FK)")
    recipient_type: Mapped[str | None] = mapped_column(String(32), comment="接收人类型")
    notify_channel: Mapped[str | None] = mapped_column(String(32), comment="渠道: SMS/WECHAT/EMAIL/WECHAT_WORK/SYSTEM")
    title: Mapped[str | None] = mapped_column(String(256))
    content: Mapped[str | None] = mapped_column(Text)
    business_no: Mapped[str | None] = mapped_column(String(32))
    notify_data: Mapped[dict | None] = mapped_column(JSONB)
    is_read: Mapped[bool] = mapped_column(Boolean, default=False)
    is_sent: Mapped[bool] = mapped_column(Boolean, default=False)
    sent_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    read_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    error_message: Mapped[str | None] = mapped_column(Text)
    retry_count: Mapped[int] = mapped_column(Integer, default=0)


class SatisfactionSurvey(TimestampMixin, Base):
    __tablename__ = "satisfaction_survey"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    customer_id: Mapped[int | None] = mapped_column(BigInteger)
    business_no: Mapped[str | None] = mapped_column(String(32))
    survey_content: Mapped[dict | None] = mapped_column(JSONB)
    response_text: Mapped[str | None] = mapped_column(Text)
    rating: Mapped[int | None] = mapped_column(Integer)
    responded_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    sent_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    status: Mapped[str | None] = mapped_column(String(32))
