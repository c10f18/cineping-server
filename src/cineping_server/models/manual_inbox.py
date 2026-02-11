from datetime import datetime
from sqlalchemy import String, Integer, DateTime, ForeignKey, UniqueConstraint, Index, func
from sqlalchemy.orm import Mapped, mapped_column

from cineping_server.models.base import Base, TimestampMixin


class ManualInboxCase(Base, TimestampMixin):
    __tablename__ = "manual_inbox_case"
    __table_args__ = (
        UniqueConstraint("raw_title", "chain_id", name="uq_inbox_title_chain"),
        Index("ix_inbox_status", "status"),
        Index("ix_inbox_raw_title", "raw_title"),
        Index("ix_inbox_chain", "chain_id"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    raw_title: Mapped[str] = mapped_column(String(300), nullable=False)
    chain_id: Mapped[int] = mapped_column(ForeignKey("theater_chain.id"), nullable=False)
    site_id: Mapped[int | None] = mapped_column(ForeignKey("site.id"))
    show_slot_id: Mapped[int | None] = mapped_column(ForeignKey("show_slot.id"))
    suggested_title_master_id: Mapped[int | None] = mapped_column(ForeignKey("title_master.id"))
    resolved_title_master_id: Mapped[int | None] = mapped_column(ForeignKey("title_master.id"))
    status: Mapped[str] = mapped_column(String(20), default="OPEN")
    resolved_by: Mapped[str | None] = mapped_column(String(50))
    resolved_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
