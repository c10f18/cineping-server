from datetime import datetime
from pydantic import BaseModel, EmailStr


class SubscribeRequest(BaseModel):
    email: EmailStr
    title_master_id: int | None = None
    chain_id: int | None = None
    region_id: int | None = None
    site_id: int | None = None
    version: str | None = None
    date_from: str | None = None
    date_until: str | None = None


class SubscribeResponse(BaseModel):
    message: str
    subscription_id: int


class SubscriptionDetail(BaseModel):
    id: int
    email: str
    title_name: str | None = None
    chain_name: str | None = None
    region_name: str | None = None
    site_name: str | None = None
    version: str | None = None
    date_from: str | None = None
    date_until: str | None = None
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}


class VerifyResponse(BaseModel):
    message: str
    email: str
