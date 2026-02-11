from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles


def create_app() -> FastAPI:
    app = FastAPI(title="CinePing", version="0.1.0", description="한국 영화관 예매 오픈 감지 알림 서비스")

    # 1. API 라우터 등록
    from cineping_server.api.v1.router import v1_router
    app.include_router(v1_router)

    # 2. Vue 정적 파일 서빙 (VUE_DEV_MODE=false일 때만)
    from cineping_server.config import settings
    if not settings.vue_dev_mode:
        frontend_dist = Path(__file__).parent.parent.parent / "frontend" / "dist"
        if frontend_dist.exists():
            app.mount("/", StaticFiles(directory=str(frontend_dist), html=True), name="frontend")

    return app
