from cineping_server.worker.celery_app import app


@app.task(name="cineping_server.worker.tasks.notification_tasks.send_booking_alert_email")
def send_booking_alert_email(subscription_id: int, show_slot_id: int):
    """예매 오픈 알림 이메일 발송"""
    # TODO: 구현
    # 1. subscription/subscriber 조회
    # 2. show_slot 정보 조회
    # 3. 이메일 렌더링
    # 4. 발송
    # 5. notification_log 기록
    pass


@app.task(name="cineping_server.worker.tasks.notification_tasks.send_verification_email")
def send_verification_email(subscriber_id: int, token: str):
    """이메일 인증 발송"""
    # TODO: 구현
    pass
