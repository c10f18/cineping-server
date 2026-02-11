# CinePing Server - CLAUDE.md

## 프로젝트 개요
CinePing 서비스 서버. FastAPI + Celery + Vue 3 + PostgreSQL.
이메일 기반 예매 오픈 알림 구독 서비스.
cineping-core 패키지를 도메인 엔진으로 참조함.

## 기술 스택
- Python 3.12, FastAPI, SQLAlchemy 2.x, Alembic
- Celery (broker: sqla+postgresql)
- Vue 3 + Vite + TypeScript
- PostgreSQL 16
- Docker Compose
- pytest

## 개발 환경 실행
```bash
# DB
docker compose -f docker-compose.dev.yml up -d postgres

# API 서버
uvicorn cineping_server.main:create_app --factory --reload --port 8000

# Celery Worker
celery -A cineping_server.worker.celery_app worker --loglevel=info --pool=solo

# Celery Beat
celery -A cineping_server.worker.celery_app beat --loglevel=info

# Vue 개발 서버 (VUE_DEV_MODE=true)
cd frontend && npm run dev
```

## 프로젝트 구조
```
src/cineping_server/
  main.py         - FastAPI app factory
  config.py       - pydantic-settings 기반 설정
  database.py     - SQLAlchemy engine, session
  models/         - SQLAlchemy ORM 모델
  schemas/        - Pydantic request/response 스키마
  api/v1/         - FastAPI 라우터 (public + admin)
  services/       - 비즈니스 로직 레이어
  worker/         - Celery 앱, 태스크
  email/          - 이메일 템플릿, 발송
  utils/          - 공통 유틸리티

frontend/         - Vue 3 + Vite
alembic/          - DB 마이그레이션
```

## 코딩 컨벤션
- 주석: # N. 내용 (간결한 ~임/~함 어투)
- import문 사용 (전체 경로 명시 X)
- 줄바꿈 최소화
- models = DB 스키마, schemas = request/response
- 서비스 레이어에 비즈니스 로직 집중 (router는 얇게)
- 모든 로직에 테스트 작성
- claude가 작성했다는 기록 남기지 않음

## DB 테이블 (14개)
- theater_chain: 극장 체인 (CGV, 메가박스, 롯데시네마)
- region: 지역 (서울, 경기 등)
- site: 극장 지점
- title_master: 정규화된 영화 타이틀
- title_alias: 체인별 타이틀 변형
- show_slot: 상영 슬롯 (핵심)
- subscriber: 이메일 구독자
- email_verification_token: 이메일 인증 토큰
- subscription: 구독 조건
- subscription_cancel_token: 구독 취소 토큰
- notification_log: 알림 발송 기록
- manual_inbox_case: 자동 매칭 실패 케이스
- admin_user: 관리자 계정
- crawl_run_log: 크롤링 실행 이력

## API 구조
- Public: POST /subscribe, /verify/{token}, GET/DELETE /subscriptions, GET /movies, /chains, /regions, /sites
- Admin: JWT 인증. CRUD (titles, inbox, subscriptions), 크롤링, 로그/상태
- Health: GET /api/v1/health

## 핵심 플로우
1. 구독: POST /subscribe -> 인증 이메일 -> POST /verify/{token}
2. 크롤링: Celery beat -> crawl_chain_schedule -> detect_booking_opens
3. 알림: 매칭 구독 찾기 -> send_booking_alert_email

## 개발 우선순위
1. DB 스키마 (Subscriber + 토큰 포함)
2. 이메일 인증 기반 구독 구현
3. Celery 기본 구조
4. TheaterAdapter 1개 (CGV) - cineping-core
5. core 매칭 엔진 연동
6. Manual Inbox
7. 오픈 감지 + 이메일 알림
8. 상태/로그 페이지
9. 체인 확장 (메가박스, 롯데시네마) - cineping-core
10. 소셜 로그인 (Phase 2)

## 진행 상황

### 완료
- [x] 프로젝트 초기 구조 생성
- [x] DB 모델 정의 (14개 테이블)
- [x] Pydantic 스키마 정의
- [x] FastAPI 앱 팩토리 + 라우터 구조
- [x] 구독 API (subscribe, verify, cancel)
- [x] 참조 데이터 API (movies, chains, regions, sites)
- [x] Admin API 기본 구조 (auth, dashboard, titles, inbox)
- [x] 서비스 레이어 기본 구조
- [x] Celery 앱 + 태스크 구조 (stub)
- [x] 이메일 발송 구조 (sender, renderer, templates)
- [x] utils (security, pagination)
- [x] Docker Compose (dev + prod)
- [x] Alembic 설정
- [x] Vue 3 프론트엔드 기본 구조
- [x] 테스트 구조 + conftest

### 진행중
- (없음)

### 예정
- [ ] Alembic 초기 마이그레이션 생성 (DB 필요)
- [ ] 이메일 인증 플로우 통합 테스트
- [ ] Celery 태스크 실제 구현
- [ ] 크롤링 서비스 (core 연동)
- [ ] 예매 오픈 감지 + 알림 발송
- [ ] Admin UI Vue 페이지 구현
- [ ] 구독 페이지 UI 구현
- [ ] 로그/상태 모니터링 페이지
- [ ] Docker 이미지 빌드 테스트
