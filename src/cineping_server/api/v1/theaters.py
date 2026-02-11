from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from cineping_server.database import get_db
from cineping_server.models.theater import TheaterChain, Region, Site

router = APIRouter()


@router.get("/chains")
def list_chains(db: Session = Depends(get_db)):
    """극장 체인 목록"""
    chains = db.query(TheaterChain).filter(TheaterChain.is_active == True).all()
    return [{"id": c.id, "code": c.code, "name": c.name} for c in chains]


@router.get("/regions")
def list_regions(db: Session = Depends(get_db)):
    """지역 목록"""
    regions = db.query(Region).order_by(Region.sort_order).all()
    return [{"id": r.id, "code": r.code, "name": r.name} for r in regions]


@router.get("/sites")
def list_sites(chain_id: int | None = Query(None), region_id: int | None = Query(None), db: Session = Depends(get_db)):
    """극장 지점 목록"""
    query = db.query(Site).filter(Site.is_active == True)
    if chain_id:
        query = query.filter(Site.chain_id == chain_id)
    if region_id:
        query = query.filter(Site.region_id == region_id)
    sites = query.order_by(Site.name).all()
    return [{"id": s.id, "chain_id": s.chain_id, "region_id": s.region_id, "chain_site_code": s.chain_site_code, "name": s.name} for s in sites]
