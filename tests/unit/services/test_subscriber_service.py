import pytest

from cineping_server.services.subscriber_service import SubscriberService


class TestSubscriberService:
    def test_get_or_create_new(self, db):
        """새 구독자 생성"""
        svc = SubscriberService(db)
        subscriber = svc.get_or_create("test@example.com")
        db.commit()
        assert subscriber.id is not None
        assert subscriber.email == "test@example.com"
        assert subscriber.is_verified is False

    def test_get_or_create_existing(self, db):
        """기존 구독자 반환"""
        svc = SubscriberService(db)
        s1 = svc.get_or_create("test@example.com")
        db.commit()
        s2 = svc.get_or_create("test@example.com")
        assert s1.id == s2.id

    def test_create_verification_token(self, db):
        """인증 토큰 생성"""
        svc = SubscriberService(db)
        subscriber = svc.get_or_create("test@example.com")
        db.flush()
        raw_token = svc.create_verification_token(subscriber)
        db.commit()
        assert raw_token is not None
        assert len(raw_token) > 0

    def test_verify_email(self, db):
        """이메일 인증 성공"""
        svc = SubscriberService(db)
        subscriber = svc.get_or_create("test@example.com")
        db.flush()
        raw_token = svc.create_verification_token(subscriber)
        db.commit()

        result = svc.verify_email(raw_token)
        db.commit()
        assert result is not None
        assert result.is_verified is True
        assert result.email == "test@example.com"

    def test_verify_email_invalid_token(self, db):
        """잘못된 토큰으로 인증 시도"""
        svc = SubscriberService(db)
        result = svc.verify_email("invalid-token")
        assert result is None

    def test_verify_email_used_token(self, db):
        """이미 사용된 토큰으로 인증 시도"""
        svc = SubscriberService(db)
        subscriber = svc.get_or_create("test@example.com")
        db.flush()
        raw_token = svc.create_verification_token(subscriber)
        db.commit()

        svc.verify_email(raw_token)
        db.commit()

        # 2. 재사용 시도
        result = svc.verify_email(raw_token)
        assert result is None

    def test_get_by_email(self, db):
        """이메일로 구독자 조회"""
        svc = SubscriberService(db)
        svc.get_or_create("test@example.com")
        db.commit()

        result = svc.get_by_email("test@example.com")
        assert result is not None
        assert result.email == "test@example.com"

    def test_get_by_email_not_found(self, db):
        """존재하지 않는 이메일"""
        svc = SubscriberService(db)
        result = svc.get_by_email("nonexistent@example.com")
        assert result is None
