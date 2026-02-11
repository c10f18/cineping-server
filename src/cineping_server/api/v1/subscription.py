from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from cineping_server.database import get_db
from cineping_server.schemas.subscriber import SubscribeRequest, SubscribeResponse
from cineping_server.schemas.common import MessageResponse
from cineping_server.services.subscriber_service import SubscriberService
from cineping_server.services.subscription_service import SubscriptionService

router = APIRouter()


@router.post("/subscribe", response_model=SubscribeResponse, status_code=status.HTTP_201_CREATED)
def subscribe(req: SubscribeRequest, db: Session = Depends(get_db)):
    """이메일 구독 신청. 인증 이메일 발송"""
    subscriber_svc = SubscriberService(db)
    subscription_svc = SubscriptionService(db)

    # 1. 구독자 조회/생성
    subscriber = subscriber_svc.get_or_create(req.email)

    # 2. 구독 생성
    filters = {}
    if req.title_master_id:
        filters["title_master_id"] = req.title_master_id
    if req.chain_id:
        filters["chain_id"] = req.chain_id
    if req.region_id:
        filters["region_id"] = req.region_id
    if req.site_id:
        filters["site_id"] = req.site_id
    if req.version:
        filters["version"] = req.version

    subscription = subscription_svc.create(subscriber.id, **filters)

    # 3. 미인증 구독자면 인증 토큰 생성 + 이메일 발송
    if not subscriber.is_verified:
        raw_token = subscriber_svc.create_verification_token(subscriber)
        # TODO: 이메일 발송 (Celery task)

    # 4. 취소 토큰 생성
    cancel_token = subscription_svc.create_cancel_token(subscription)

    db.commit()
    return SubscribeResponse(message="구독이 신청되었습니다. 이메일을 확인해주세요.", subscription_id=subscription.id)


@router.delete("/subscriptions/{cancel_token}", response_model=MessageResponse)
def cancel_subscription(cancel_token: str, db: Session = Depends(get_db)):
    """구독 취소"""
    subscription_svc = SubscriptionService(db)
    subscription = subscription_svc.cancel_by_token(cancel_token)
    if not subscription:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="유효하지 않은 취소 링크")
    db.commit()
    return MessageResponse(message="구독이 취소되었습니다.")
