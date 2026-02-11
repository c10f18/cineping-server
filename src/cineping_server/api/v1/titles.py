from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from cineping_server.database import get_db
from cineping_server.services.title_service import TitleService

router = APIRouter()


@router.get("/movies")
def list_movies(q: str | None = Query(None, description="검색어"), db: Session = Depends(get_db)):
    """영화 목록 조회"""
    svc = TitleService(db)
    if q:
        titles = svc.search(q)
    else:
        titles = svc.get_all_active()
    return [{"id": t.id, "display_name": t.display_name, "release_date": str(t.release_date) if t.release_date else None} for t in titles]
