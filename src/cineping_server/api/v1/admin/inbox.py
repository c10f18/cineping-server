from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.orm import Session

from cineping_server.database import get_db
from cineping_server.api.deps import get_current_admin
from cineping_server.services.inbox_service import InboxService

router = APIRouter()


class ResolveRequest(BaseModel):
    title_master_id: int


@router.get("/inbox")
def list_inbox(admin: dict = Depends(get_current_admin), db: Session = Depends(get_db)):
    """오픈된 인박스 케이스 목록"""
    svc = InboxService(db)
    cases = svc.get_open_cases()
    return [{"id": c.id, "raw_title": c.raw_title, "chain_id": c.chain_id, "suggested_title_master_id": c.suggested_title_master_id, "status": c.status, "created_at": str(c.created_at)} for c in cases]


@router.put("/inbox/{case_id}/resolve")
def resolve_case(case_id: int, req: ResolveRequest, admin: dict = Depends(get_current_admin), db: Session = Depends(get_db)):
    """인박스 케이스 해결"""
    svc = InboxService(db)
    case = svc.resolve(case_id, req.title_master_id, admin["username"])
    if not case:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="케이스 미존재")
    db.commit()
    return {"id": case.id, "status": case.status}


@router.put("/inbox/{case_id}/ignore")
def ignore_case(case_id: int, admin: dict = Depends(get_current_admin), db: Session = Depends(get_db)):
    """인박스 케이스 무시"""
    svc = InboxService(db)
    case = svc.ignore(case_id, admin["username"])
    if not case:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="케이스 미존재")
    db.commit()
    return {"id": case.id, "status": case.status}
