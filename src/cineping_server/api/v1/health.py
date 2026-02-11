from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from cineping_server.database import get_db

router = APIRouter()


@router.get("/health")
def health_check(db: Session = Depends(get_db)):
    """시스템 상태 확인"""
    checks = {"status": "ok", "db": "unknown"}
    try:
        db.execute(text("SELECT 1"))
        checks["db"] = "connected"
    except Exception as e:
        checks["db"] = f"error: {str(e)}"
        checks["status"] = "degraded"
    return checks
