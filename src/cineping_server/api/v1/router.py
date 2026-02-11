from fastapi import APIRouter

from cineping_server.api.v1.subscription import router as subscription_router
from cineping_server.api.v1.verification import router as verification_router
from cineping_server.api.v1.titles import router as titles_router
from cineping_server.api.v1.theaters import router as theaters_router
from cineping_server.api.v1.health import router as health_router
from cineping_server.api.v1.admin.router import router as admin_router

v1_router = APIRouter(prefix="/api/v1")
v1_router.include_router(subscription_router, tags=["구독"])
v1_router.include_router(verification_router, tags=["인증"])
v1_router.include_router(titles_router, tags=["영화"])
v1_router.include_router(theaters_router, tags=["극장"])
v1_router.include_router(health_router, tags=["상태"])
v1_router.include_router(admin_router, prefix="/admin", tags=["관리자"])
