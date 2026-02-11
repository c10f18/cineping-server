from datetime import date, datetime
from pydantic import BaseModel


class SubscriptionCreate(BaseModel):
    title_master_id: int | None = None
    chain_id: int | None = None
    region_id: int | None = None
    site_id: int | None = None
    version: str | None = None
    date_from: date | None = None
    date_until: date | None = None


class SubscriptionOut(BaseModel):
    id: int
    subscriber_id: int
    title_master_id: int | None
    chain_id: int | None
    region_id: int | None
    site_id: int | None
    version: str | None
    date_from: date | None
    date_until: date | None
    is_active: bool
    notify_count: int
    last_notified_at: datetime | None
    created_at: datetime

    model_config = {"from_attributes": True}
