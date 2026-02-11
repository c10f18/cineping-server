from datetime import datetime, timedelta, timezone

from sqlalchemy.orm import Session

from cineping_server.config import settings
from cineping_server.models.subscription import Subscription, SubscriptionCancelToken
from cineping_server.utils.security import generate_token, hash_token


class SubscriptionService:
    def __init__(self, db: Session):
        self.db = db

    def create(self, subscriber_id: int, **filters) -> Subscription:
        """구독 생성"""
        subscription = Subscription(subscriber_id=subscriber_id, **filters)
        self.db.add(subscription)
        self.db.flush()
        return subscription

    def get_by_id(self, subscription_id: int) -> Subscription | None:
        return self.db.query(Subscription).filter(Subscription.id == subscription_id).first()

    def get_active_by_subscriber(self, subscriber_id: int) -> list[Subscription]:
        return self.db.query(Subscription).filter(Subscription.subscriber_id == subscriber_id, Subscription.is_active == True).all()

    def create_cancel_token(self, subscription: Subscription) -> str:
        """취소 토큰 생성. 원본 토큰 반환"""
        raw_token = generate_token()
        token = SubscriptionCancelToken(
            subscription_id=subscription.id,
            token_hash=hash_token(raw_token),
            expires_at=datetime.now(timezone.utc) + timedelta(days=settings.cancel_token_expire_days),
        )
        self.db.add(token)
        self.db.flush()
        return raw_token

    def cancel_by_token(self, raw_token: str) -> Subscription | None:
        """토큰으로 구독 취소. 성공 시 Subscription 반환"""
        token_hash = hash_token(raw_token)
        token = self.db.query(SubscriptionCancelToken).filter(
            SubscriptionCancelToken.token_hash == token_hash,
            SubscriptionCancelToken.is_used == False,
            SubscriptionCancelToken.expires_at > datetime.now(timezone.utc),
        ).first()
        if not token:
            return None

        token.is_used = True
        subscription = token.subscription
        subscription.is_active = False
        self.db.flush()
        return subscription

    def find_matching(self, title_master_id: int | None = None, chain_id: int | None = None, region_id: int | None = None, site_id: int | None = None, version: str | None = None) -> list[Subscription]:
        """조건에 매칭되는 활성 구독 목록 조회"""
        query = self.db.query(Subscription).filter(Subscription.is_active == True)

        # 1. 각 필터 조건이 None이면 "전체"를 의미함
        if title_master_id:
            query = query.filter((Subscription.title_master_id == title_master_id) | (Subscription.title_master_id == None))
        if chain_id:
            query = query.filter((Subscription.chain_id == chain_id) | (Subscription.chain_id == None))
        if region_id:
            query = query.filter((Subscription.region_id == region_id) | (Subscription.region_id == None))
        if site_id:
            query = query.filter((Subscription.site_id == site_id) | (Subscription.site_id == None))
        if version:
            query = query.filter((Subscription.version == version) | (Subscription.version == None))

        return query.all()
