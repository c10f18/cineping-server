from datetime import datetime, timedelta, timezone

from sqlalchemy.orm import Session

from cineping_server.config import settings
from cineping_server.models.subscriber import Subscriber, EmailVerificationToken
from cineping_server.utils.security import generate_token, hash_token


class SubscriberService:
    def __init__(self, db: Session):
        self.db = db

    def get_or_create(self, email: str) -> Subscriber:
        """이메일로 구독자 조회 또는 생성"""
        subscriber = self.db.query(Subscriber).filter(Subscriber.email == email).first()
        if not subscriber:
            subscriber = Subscriber(email=email)
            self.db.add(subscriber)
            self.db.flush()
        return subscriber

    def get_by_email(self, email: str) -> Subscriber | None:
        return self.db.query(Subscriber).filter(Subscriber.email == email).first()

    def get_by_id(self, subscriber_id: int) -> Subscriber | None:
        return self.db.query(Subscriber).filter(Subscriber.id == subscriber_id).first()

    def create_verification_token(self, subscriber: Subscriber) -> str:
        """인증 토큰 생성. 원본 토큰 반환 (해시는 DB 저장)"""
        raw_token = generate_token()
        token = EmailVerificationToken(
            subscriber_id=subscriber.id,
            token_hash=hash_token(raw_token),
            expires_at=datetime.now(timezone.utc) + timedelta(hours=settings.verification_token_expire_hours),
        )
        self.db.add(token)
        self.db.flush()
        return raw_token

    def verify_email(self, raw_token: str) -> Subscriber | None:
        """토큰으로 이메일 인증 처리. 성공 시 Subscriber 반환"""
        token_hash = hash_token(raw_token)
        token = self.db.query(EmailVerificationToken).filter(
            EmailVerificationToken.token_hash == token_hash,
            EmailVerificationToken.is_used == False,
            EmailVerificationToken.expires_at > datetime.now(timezone.utc),
        ).first()
        if not token:
            return None

        token.is_used = True
        subscriber = token.subscriber
        subscriber.is_verified = True
        subscriber.verified_at = datetime.now(timezone.utc)
        self.db.flush()
        return subscriber
