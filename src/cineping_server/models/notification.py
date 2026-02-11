from datetime import datetime
from sqlalchemy import String, Integer, Text, DateTime, ForeignKey, Index, func
from sqlalchemy.orm import Mapped, mapped_column

from cineping_server.models.base import Base


class NotificationLog(Base):
    __tablename__ = "notification_log"
    __table_args__ = (
        Index("ix_notif_subscription", "subscription_id"),
        Index("ix_notif_subscriber", "subscriber_id"),
        Index("ix_notif_status", "status"),
        Index("ix_notif_created", "created_at"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    subscription_id: Mapped[int] = mapped_column(ForeignKey("subscription.id"), nullable=False)
    subscriber_id: Mapped[int] = mapped_column(ForeignKey("subscriber.id"), nullable=False)
    show_slot_id: Mapped[int | None] = mapped_column(ForeignKey("show_slot.id"))
    email_subject: Mapped[str | None] = mapped_column(String(300))
    email_to: Mapped[str] = mapped_column(String(255), nullable=False)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="PENDING")
    error_message: Mapped[str | None] = mapped_column(Text)
    sent_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
