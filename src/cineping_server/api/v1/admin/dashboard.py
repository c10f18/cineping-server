from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from cineping_server.database import get_db
from cineping_server.api.deps import get_current_admin
from cineping_server.models.subscriber import Subscriber
from cineping_server.models.subscription import Subscription
from cineping_server.models.manual_inbox import ManualInboxCase
from cineping_server.models.crawl_log import CrawlRunLog

router = APIRouter()


@router.get("/dashboard/stats")
def dashboard_stats(admin: dict = Depends(get_current_admin), db: Session = Depends(get_db)):
    """대시보드 통계"""
    return {
        "total_subscribers": db.query(func.count(Subscriber.id)).scalar(),
        "verified_subscribers": db.query(func.count(Subscriber.id)).filter(Subscriber.is_verified == True).scalar(),
        "active_subscriptions": db.query(func.count(Subscription.id)).filter(Subscription.is_active == True).scalar(),
        "open_inbox_cases": db.query(func.count(ManualInboxCase.id)).filter(ManualInboxCase.status == "OPEN").scalar(),
        "recent_crawls": db.query(CrawlRunLog).order_by(CrawlRunLog.started_at.desc()).limit(5).all(),
    }
