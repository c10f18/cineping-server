from fastapi import APIRouter

from cineping_server.api.v1.admin.auth import router as auth_router
from cineping_server.api.v1.admin.dashboard import router as dashboard_router
from cineping_server.api.v1.admin.titles import router as titles_router
from cineping_server.api.v1.admin.inbox import router as inbox_router

router = APIRouter()
router.include_router(auth_router)
router.include_router(dashboard_router)
router.include_router(titles_router)
router.include_router(inbox_router)
