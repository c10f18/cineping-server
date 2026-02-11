from sqlalchemy import String, Integer, Boolean, ForeignKey, UniqueConstraint, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship

from cineping_server.models.base import Base, TimestampMixin


class TheaterChain(Base, TimestampMixin):
    __tablename__ = "theater_chain"

    id: Mapped[int] = mapped_column(primary_key=True)
    code: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    sites: Mapped[list["Site"]] = relationship(back_populates="chain")


class Region(Base, TimestampMixin):
    __tablename__ = "region"

    id: Mapped[int] = mapped_column(primary_key=True)
    code: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    sort_order: Mapped[int] = mapped_column(Integer, default=0)

    sites: Mapped[list["Site"]] = relationship(back_populates="region")


class Site(Base, TimestampMixin):
    __tablename__ = "site"
    __table_args__ = (
        UniqueConstraint("chain_id", "chain_site_code", name="uq_site_chain_code"),
        Index("ix_site_chain_id", "chain_id"),
        Index("ix_site_region_id", "region_id"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    chain_id: Mapped[int] = mapped_column(ForeignKey("theater_chain.id"), nullable=False)
    region_id: Mapped[int] = mapped_column(ForeignKey("region.id"), nullable=False)
    chain_site_code: Mapped[str] = mapped_column(String(20), nullable=False)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    chain: Mapped["TheaterChain"] = relationship(back_populates="sites")
    region: Mapped["Region"] = relationship(back_populates="sites")
