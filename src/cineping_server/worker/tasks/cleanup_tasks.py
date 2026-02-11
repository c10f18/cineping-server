from cineping_server.worker.celery_app import app


@app.task(name="cineping_server.worker.tasks.cleanup_tasks.cleanup_expired_tokens")
def cleanup_expired_tokens():
    """만료된 토큰 정리"""
    # TODO: 구현
    # 1. email_verification_token에서 만료 + 미사용 삭제
    # 2. subscription_cancel_token에서 만료 + 미사용 삭제
    pass
