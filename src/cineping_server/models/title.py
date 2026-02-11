from datetime import date
from sqlalchemy import String, Boolean, Date, ForeignKey, UniqueConstraint, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship

from cineping_server.models.base import Base, TimestampMixin


class TitleMaster(Base, TimestampMixin):
    __tablename__ = "title_master"
    __table_args__ = (
        Index("ix_title_master_normalized", "normalized_name"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    normalized_name: Mapped[str] = mapped_column(String(200), nullable=False)
    display_name: Mapped[str] = mapped_column(String(200), nullable=False)
    kobis_code: Mapped[str | None] = mapped_column(String(20))
    release_date: Mapped[date | None] = mapped_column(Date)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    aliases: Mapped[list["TitleAlias"]] = relationship(back_populates="title_master", cascade="all, delete-orphan")


class TitleAlias(Base):
    __tablename__ = "title_alias"
    __table_args__ = (
        UniqueConstraint("alias", "chain_id", name="uq_title_alias_chain"),
        Index("ix_title_alias_master", "title_master_id"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    title_master_id: Mapped[int] = mapped_column(ForeignKey("title_master.id", ondelete="CASCADE"), nullable=False)
    alias: Mapped[str] = mapped_column(String(200), nullable=False)
    chain_id: Mapped[int | None] = mapped_column(ForeignKey("theater_chain.id"))
    created_at = TimestampMixin.created_at

    title_master: Mapped["TitleMaster"] = relationship(back_populates="aliases")
