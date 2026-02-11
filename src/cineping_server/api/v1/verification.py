from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from cineping_server.database import get_db
from cineping_server.schemas.subscriber import VerifyResponse
from cineping_server.services.subscriber_service import SubscriberService

router = APIRouter()


@router.post("/verify/{token}", response_model=VerifyResponse)
def verify_email(token: str, db: Session = Depends(get_db)):
    """이메일 인증"""
    subscriber_svc = SubscriberService(db)
    subscriber = subscriber_svc.verify_email(token)
    if not subscriber:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="유효하지 않거나 만료된 인증 링크")
    db.commit()
    return VerifyResponse(message="이메일 인증이 완료되었습니다.", email=subscriber.email)
