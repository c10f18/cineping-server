from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # 1. Database
    database_url: str = "postgresql://cineping:password@localhost:5432/cineping"

    # 2. Celery
    celery_broker_url: str = "sqla+postgresql://cineping:password@localhost:5432/cineping"
    celery_result_backend: str = "db+postgresql://cineping:password@localhost:5432/cineping"

    # 3. Security
    secret_key: str = "dev-secret-key-change-in-production"
    access_token_expire_minutes: int = 60 * 24
    algorithm: str = "HS256"
    admin_username: str = "admin"
    admin_password: str = "changeme"

    # 4. SMTP
    smtp_host: str = "smtp.gmail.com"
    smtp_port: int = 587
    smtp_user: str = ""
    smtp_password: str = ""
    smtp_from: str = "noreply@cineping.com"
    smtp_from_name: str = "CinePing"

    # 5. Vue
    vue_dev_mode: bool = True

    # 6. App
    app_base_url: str = "http://localhost:8000"
    debug: bool = True

    # 7. Token
    verification_token_expire_hours: int = 24
    cancel_token_expire_days: int = 365

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()
