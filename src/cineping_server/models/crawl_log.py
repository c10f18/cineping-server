from datetime import date, datetime
from sqlalchemy import String, Integer, Date, Text, DateTime, Index, func
from sqlalchemy.orm import Mapped, mapped_column

from cineping_server.models.base import Base


class CrawlRunLog(Base):
    __tablename__ = "crawl_run_log"
    __table_args__ = (
        Index("ix_crawl_chain_started", "chain_code", "started_at"),
        Index("ix_crawl_status", "status"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    chain_code: Mapped[str] = mapped_column(String(20), nullable=False)
    site_code: Mapped[str | None] = mapped_column(String(20))
    target_date: Mapped[date | None] = mapped_column(Date)
    status: Mapped[str] = mapped_column(String(20), nullable=False)
    slots_found: Mapped[int] = mapped_column(Integer, default=0)
    new_slots: Mapped[int] = mapped_column(Integer, default=0)
    error_message: Mapped[str | None] = mapped_column(Text)
    started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    finished_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
