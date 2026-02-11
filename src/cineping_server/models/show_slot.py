from datetime import date, time, datetime
from sqlalchemy import String, Integer, Boolean, Date, Time, DateTime, ForeignKey, UniqueConstraint, Index, func
from sqlalchemy.orm import Mapped, mapped_column

from cineping_server.models.base import Base, TimestampMixin


class ShowSlot(Base, TimestampMixin):
    __tablename__ = "show_slot"
    __table_args__ = (
        UniqueConstraint("site_id", "raw_title", "screen_name", "show_date", "show_time", name="uq_show_slot"),
        Index("ix_show_slot_site_date", "site_id", "show_date"),
        Index("ix_show_slot_title_date", "title_master_id", "show_date"),
        Index("ix_show_slot_date_bookable", "show_date", "is_bookable"),
        Index("ix_show_slot_first_seen", "first_seen_at"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    site_id: Mapped[int] = mapped_column(ForeignKey("site.id"), nullable=False)
    title_master_id: Mapped[int | None] = mapped_column(ForeignKey("title_master.id"))
    raw_title: Mapped[str] = mapped_column(String(300), nullable=False)
    screen_name: Mapped[str | None] = mapped_column(String(100))
    screen_type: Mapped[str | None] = mapped_column(String(50))
    version: Mapped[str] = mapped_column(String(10), default="UNKNOWN")
    show_date: Mapped[date] = mapped_column(Date, nullable=False)
    show_time: Mapped[time] = mapped_column(Time, nullable=False)
    end_time: Mapped[time | None] = mapped_column(Time)
    total_seats: Mapped[int | None] = mapped_column(Integer)
    available_seats: Mapped[int | None] = mapped_column(Integer)
    booking_url: Mapped[str | None] = mapped_column(String(500))
    is_bookable: Mapped[bool] = mapped_column(Boolean, default=False)
    first_seen_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    last_seen_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
