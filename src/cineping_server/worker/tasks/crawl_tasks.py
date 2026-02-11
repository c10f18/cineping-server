from cineping_server.worker.celery_app import app


@app.task(name="cineping_server.worker.tasks.crawl_tasks.crawl_chain_schedule")
def crawl_chain_schedule(chain_code: str):
    """체인별 정기 크롤링 태스크"""
    # TODO: 크롤링 구현
    # 1. AdapterRegistry에서 어댑터 조회
    # 2. 활성 사이트 목록 조회
    # 3. 각 사이트별 show_slot 크롤링
    # 4. DB 저장 (upsert)
    # 5. 미매칭 타이틀 → manual_inbox_case 생성
    # 6. detect_booking_opens 태스크 체이닝
    pass


@app.task(name="cineping_server.worker.tasks.crawl_tasks.crawl_single_site")
def crawl_single_site(chain_code: str, site_code: str, target_date: str):
    """단일 사이트 크롤링 (관리자 수동 트리거용)"""
    # TODO: 구현
    pass
