from datetime import date, datetime
from sqlalchemy import String, Integer, Boolean, Date, DateTime, ForeignKey, Index, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from cineping_server.models.base import Base, TimestampMixin


class Subscription(Base, TimestampMixin):
    __tablename__ = "subscription"
    __table_args__ = (
        Index("ix_subscription_subscriber", "subscriber_id"),
        Index("ix_subscription_title", "title_master_id"),
        Index("ix_subscription_active", "is_active"),
        Index("ix_subscription_chain", "chain_id"),
        Index("ix_subscription_region", "region_id"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    subscriber_id: Mapped[int] = mapped_column(ForeignKey("subscriber.id", ondelete="CASCADE"), nullable=False)
    title_master_id: Mapped[int | None] = mapped_column(ForeignKey("title_master.id"))
    chain_id: Mapped[int | None] = mapped_column(ForeignKey("theater_chain.id"))
    region_id: Mapped[int | None] = mapped_column(ForeignKey("region.id"))
    site_id: Mapped[int | None] = mapped_column(ForeignKey("site.id"))
    version: Mapped[str | None] = mapped_column(String(10))
    date_from: Mapped[date | None] = mapped_column(Date)
    date_until: Mapped[date | None] = mapped_column(Date)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    notify_count: Mapped[int] = mapped_column(Integer, default=0)
    last_notified_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    subscriber: Mapped["Subscriber"] = relationship(back_populates="subscriptions")
    cancel_tokens: Mapped[list["SubscriptionCancelToken"]] = relationship(back_populates="subscription", cascade="all, delete-orphan")


class SubscriptionCancelToken(Base):
    __tablename__ = "subscription_cancel_token"
    __table_args__ = (
        Index("ix_sct_token_hash", "token_hash"),
        Index("ix_sct_subscription", "subscription_id"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    subscription_id: Mapped[int] = mapped_column(ForeignKey("subscription.id", ondelete="CASCADE"), nullable=False)
    token_hash: Mapped[str] = mapped_column(String(128), nullable=False)
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    is_used: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    subscription: Mapped["Subscription"] = relationship(back_populates="cancel_tokens")
