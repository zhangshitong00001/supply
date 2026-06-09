# =============================================================================
# Chuanliang Supply Chain System — Application Configuration
# =============================================================================

from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import cached_property
from urllib.parse import quote_plus


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    # ---- Application ----
    APP_NAME: str = "Chuanliang Supply Chain"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    ENVIRONMENT: str = "development"  # development / testing / production

    # ---- Server ----
    HOST: str = "0.0.0.0"
    PORT: int = 8080
    WORKERS: int = 4

    # ---- Database ----
    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_NAME: str = "chuanliang"
    DB_USER: str = "chuanliang"
    DB_PASSWORD: str = "chuanliang123"
    DB_POOL_SIZE: int = 20
    DB_MAX_OVERFLOW: int = 10
    DB_POOL_TIMEOUT: int = 30
    DB_POOL_RECYCLE: int = 3600
    DB_POOL_PRE_PING: bool = True
    DB_ECHO: bool = False

    @cached_property
    def database_url(self) -> str:
        """Async database URL (asyncpg). Supports Unix sockets when DB_HOST starts with /."""
        user = quote_plus(self.DB_USER)
        pwd = quote_plus(self.DB_PASSWORD)
        if self.DB_HOST.startswith("/"):
            host = quote_plus(self.DB_HOST)
            return (
                f"postgresql+asyncpg://{user}:{pwd}"
                f"@/{self.DB_NAME}?host={host}&port={self.DB_PORT}"
            )
        return (
            f"postgresql+asyncpg://{user}:{pwd}"
            f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        )

    @cached_property
    def sync_database_url(self) -> str:
        """For Alembic migrations (synchronous driver). Supports Unix sockets when DB_HOST starts with /."""
        user = quote_plus(self.DB_USER)
        pwd = quote_plus(self.DB_PASSWORD)
        if self.DB_HOST.startswith("/"):
            host = quote_plus(self.DB_HOST)
            return (
                f"postgresql://{user}:{pwd}"
                f"@/{self.DB_NAME}?host={host}&port={self.DB_PORT}"
            )
        return (
            f"postgresql://{user}:{pwd}"
            f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        )

    # ---- Redis ----
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_PASSWORD: str = "chuanliang123"
    REDIS_DB: int = 0
    REDIS_MAX_CONNECTIONS: int = 50

    @cached_property
    def redis_url(self) -> str:
        return f"redis://:{self.REDIS_PASSWORD}@{self.REDIS_HOST}:{self.REDIS_PORT}/{self.REDIS_DB}"

    # ---- RabbitMQ ----
    RABBITMQ_HOST: str = "localhost"
    RABBITMQ_PORT: int = 5672
    RABBITMQ_USER: str = "chuanliang"
    RABBITMQ_PASSWORD: str = "chuanliang123"

    @cached_property
    def celery_broker_url(self) -> str:
        return (
            f"amqp://{self.RABBITMQ_USER}:{self.RABBITMQ_PASSWORD}"
            f"@{self.RABBITMQ_HOST}:{self.RABBITMQ_PORT}/"
        )

    # ---- MinIO ----
    MINIO_ENDPOINT: str = "localhost:9000"
    MINIO_ACCESS_KEY: str = "minioadmin"
    MINIO_SECRET_KEY: str = "minioadmin123"
    MINIO_BUCKET: str = "chuanliang"
    MINIO_SECURE: bool = False

    # ---- Elasticsearch ----
    ES_HOST: str = "localhost"
    ES_PORT: int = 9200

    # ---- JWT ----
    JWT_SECRET: str = "chuanliang-jwt-secret-key-2024-change-in-production"
    JWT_ALGORITHM: str = "HS256"
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440  # 24 hours
    JWT_REFRESH_TOKEN_EXPIRE_MINUTES: int = 10080  # 7 days

    # ---- CORS ----
    CORS_ORIGINS: list[str] = [
        "http://localhost:3000",
        "http://localhost:5173",
    ]

    # ---- Rate Limiting ----
    RATE_LIMIT_ENABLED: bool = True
    RATE_LIMIT_DEFAULT: str = "100/minute"

    # ---- Anti-Crawl ----
    ANTI_CRAWL_ENABLED: bool = True
    ANTI_CRAWL_UA_CHECK: bool = True
    ANTI_CRAWL_BEHAVIOR_CHECK: bool = True

    # ---- Session ----
    MAX_CONCURRENT_SESSIONS: int = 5
    SESSION_IP_CHECK: bool = False

    # ---- Data Mask ----
    DATA_MASK_ENABLED: bool = True

    # ---- Logging ----
    LOG_LEVEL: str = "INFO"
    LOG_FORMAT: str = "json"  # json or console


settings = Settings()
