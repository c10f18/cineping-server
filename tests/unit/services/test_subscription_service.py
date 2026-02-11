import pytest

from cineping_server.services.subscriber_service import SubscriberService
from cineping_server.services.subscription_service import SubscriptionService


class TestSubscriptionService:
    def _create_subscriber(self, db):
        svc = SubscriberService(db)
        subscriber = svc.get_or_create("test@example.com")
        db.flush()
        return subscriber

    def test_create_subscription(self, db):
        """구독 생성"""
        subscriber = self._create_subscriber(db)
        svc = SubscriptionService(db)
        sub = svc.create(subscriber.id, title_master_id=1)
        db.commit()
        assert sub.id is not None
        assert sub.subscriber_id == subscriber.id
        assert sub.title_master_id == 1
        assert sub.is_active is True

    def test_create_cancel_token(self, db):
        """취소 토큰 생성"""
        subscriber = self._create_subscriber(db)
        svc = SubscriptionService(db)
        sub = svc.create(subscriber.id)
        db.flush()
        raw_token = svc.create_cancel_token(sub)
        db.commit()
        assert raw_token is not None

    def test_cancel_by_token(self, db):
        """토큰으로 구독 취소"""
        subscriber = self._create_subscriber(db)
        svc = SubscriptionService(db)
        sub = svc.create(subscriber.id)
        db.flush()
        raw_token = svc.create_cancel_token(sub)
        db.commit()

        result = svc.cancel_by_token(raw_token)
        db.commit()
        assert result is not None
        assert result.is_active is False

    def test_cancel_invalid_token(self, db):
        """잘못된 토큰으로 취소"""
        svc = SubscriptionService(db)
        result = svc.cancel_by_token("invalid-token")
        assert result is None

    def test_get_active_by_subscriber(self, db):
        """활성 구독 조회"""
        subscriber = self._create_subscriber(db)
        svc = SubscriptionService(db)
        svc.create(subscriber.id, title_master_id=1)
        svc.create(subscriber.id, title_master_id=2)
        db.commit()

        active = svc.get_active_by_subscriber(subscriber.id)
        assert len(active) == 2
