from celery import Celery

from cineping_server.config import settings

app = Celery("cineping")

app.conf.update(
    broker_url=settings.celery_broker_url,
    result_backend=settings.celery_result_backend,
    broker_transport_options={"polling_interval": 3},
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    timezone="Asia/Seoul",
    enable_utc=True,
    task_track_started=True,
    task_acks_late=True,
)

# 1. 태스크 자동 발견
app.autodiscover_tasks(["cineping_server.worker.tasks"])

# 2. Beat 스케줄 (크롤링 주기)
app.conf.beat_schedule = {
    "crawl-cgv": {
        "task": "cineping_server.worker.tasks.crawl_tasks.crawl_chain_schedule",
        "schedule": 900.0,  # 15분
        "args": ("cgv",),
    },
    "crawl-megabox": {
        "task": "cineping_server.worker.tasks.crawl_tasks.crawl_chain_schedule",
        "schedule": 900.0,
        "args": ("megabox",),
        "options": {"countdown": 300},  # 5분 지연
    },
    "crawl-lottecinema": {
        "task": "cineping_server.worker.tasks.crawl_tasks.crawl_chain_schedule",
        "schedule": 900.0,
        "args": ("lottecinema",),
        "options": {"countdown": 600},  # 10분 지연
    },
    "cleanup-expired-tokens": {
        "task": "cineping_server.worker.tasks.cleanup_tasks.cleanup_expired_tokens",
        "schedule": 86400.0,  # 24시간
    },
}
