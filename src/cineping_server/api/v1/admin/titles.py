from fastapi import APIRouter, Depends, HTTPException, status, Query
from pydantic import BaseModel
from sqlalchemy.orm import Session

from cineping_server.database import get_db
from cineping_server.api.deps import get_current_admin
from cineping_server.services.title_service import TitleService

router = APIRouter()


class TitleCreateRequest(BaseModel):
    display_name: str
    normalized_name: str
    kobis_code: str | None = None
    release_date: str | None = None


class AliasCreateRequest(BaseModel):
    alias: str
    chain_id: int | None = None


@router.get("/titles")
def list_titles(q: str | None = Query(None), admin: dict = Depends(get_current_admin), db: Session = Depends(get_db)):
    """타이틀 목록 조회"""
    svc = TitleService(db)
    if q:
        titles = svc.search(q)
    else:
        titles = svc.get_all_active()
    return [{"id": t.id, "display_name": t.display_name, "normalized_name": t.normalized_name, "aliases": [{"id": a.id, "alias": a.alias, "chain_id": a.chain_id} for a in t.aliases]} for t in titles]


@router.post("/titles", status_code=status.HTTP_201_CREATED)
def create_title(req: TitleCreateRequest, admin: dict = Depends(get_current_admin), db: Session = Depends(get_db)):
    """타이틀 생성"""
    svc = TitleService(db)
    title = svc.create(display_name=req.display_name, normalized_name=req.normalized_name, kobis_code=req.kobis_code)
    db.commit()
    return {"id": title.id, "display_name": title.display_name}


@router.post("/titles/{title_id}/aliases", status_code=status.HTTP_201_CREATED)
def add_alias(title_id: int, req: AliasCreateRequest, admin: dict = Depends(get_current_admin), db: Session = Depends(get_db)):
    """타이틀 별칭 추가"""
    svc = TitleService(db)
    title = svc.get_by_id(title_id)
    if not title:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="타이틀 미존재")
    alias = svc.add_alias(title_id, req.alias, req.chain_id)
    db.commit()
    return {"id": alias.id, "alias": alias.alias}
