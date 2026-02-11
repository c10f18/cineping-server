# CinePing Server

한국 영화관 예매 오픈 감지 알림 서비스 서버.

## Overview

FastAPI + Celery + Vue 3 기반 서비스. 이메일 구독 방식으로 예매 오픈 알림 제공.

## Tech Stack

- Python 3.12+, FastAPI, SQLAlchemy 2.x, Alembic
- Celery (broker: PostgreSQL)
- Vue 3 + Vite + TypeScript
- PostgreSQL 16
- Docker Compose

## Getting Started

### Prerequisites

- Python 3.12+
- PostgreSQL 16
- Node.js 20+ (프론트엔드)

### Installation

```bash
# .env 설정
cp .env.example .env

# Python 패키지
pip install -e ../cineping-core
pip install -e ".[dev]"

# DB 마이그레이션
alembic upgrade head

# 프론트엔드
cd frontend && npm install
```

### Running

```bash
# API 서버
uvicorn cineping_server.main:create_app --factory --reload --port 8000

# Celery Worker
celery -A cineping_server.worker.celery_app worker --loglevel=info --pool=solo

# Celery Beat
celery -A cineping_server.worker.celery_app beat --loglevel=info

# Vue 개발 서버 (VUE_DEV_MODE=true)
cd frontend && npm run dev
```

## API Documentation

- Swagger: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Testing

```bash
pytest tests/ -v
```
