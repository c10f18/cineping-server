from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.orm import Session

from cineping_server.database import get_db
from cineping_server.services.admin_service import AdminService

router = APIRouter()


class LoginRequest(BaseModel):
    username: str
    password: str


class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


@router.post("/login", response_model=LoginResponse)
def admin_login(req: LoginRequest, db: Session = Depends(get_db)):
    """관리자 로그인"""
    svc = AdminService(db)
    token = svc.authenticate(req.username, req.password)
    if not token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="잘못된 인증 정보")
    return LoginResponse(access_token=token)
