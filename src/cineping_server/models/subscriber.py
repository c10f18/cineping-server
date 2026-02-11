from datetime import datetime
from sqlalchemy import String, Boolean, DateTime, ForeignKey, Index, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from cineping_server.models.base import Base, TimestampMixin


class Subscriber(Base, TimestampMixin):
    __tablename__ = "subscriber"
    __table_args__ = (
        Index("ix_subscriber_email", "email"),
        Index("ix_subscriber_verified", "is_verified"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    is_verified: Mapped[bool] = mapped_column(Boolean, default=False)
    verified_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    verification_tokens: Mapped[list["EmailVerificationToken"]] = relationship(back_populates="subscriber", cascade="all, delete-orphan")
    subscriptions: Mapped[list["Subscription"]] = relationship(back_populates="subscriber", cascade="all, delete-orphan")


class EmailVerificationToken(Base):
    __tablename__ = "email_verification_token"
    __table_args__ = (
        Index("ix_evt_token_hash", "token_hash"),
        Index("ix_evt_subscriber", "subscriber_id"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    subscriber_id: Mapped[int] = mapped_column(ForeignKey("subscriber.id", ondelete="CASCADE"), nullable=False)
    token_hash: Mapped[str] = mapped_column(String(128), nullable=False)
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    is_used: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    subscriber: Mapped["Subscriber"] = relationship(back_populates="verification_tokens")
