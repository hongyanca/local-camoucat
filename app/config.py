from functools import lru_cache
import logging
from typing import Literal

from pydantic import AliasChoices, Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

CamoucatHeadlessMode = bool | Literal["virtual", "virtual-gpu"]


class Settings(BaseSettings):
    api_key: SecretStr = Field(description="Shared secret required to call the API.")
    request_timeout_seconds: float = Field(default=30.0, gt=0, le=300)
    max_url_length: int = Field(default=2048, ge=128, le=8192)
    allow_private_ips: bool = False
    log_level: str = "INFO"
    camoucat_headless: CamoucatHeadlessMode = Field(
        default="virtual",
        validation_alias=AliasChoices("camoucat_headless", "camoufox_headless"),
    )
    camoucat_wait_until: Literal["commit", "domcontentloaded", "load", "networkidle"] = Field(
        default="networkidle",
        validation_alias=AliasChoices("camoucat_wait_until", "camoufox_wait_until"),
    )
    camoucat_post_load_wait_ms: int = Field(
        default=0,
        ge=0,
        le=10_000,
        validation_alias=AliasChoices(
            "camoucat_post_load_wait_ms", "camoufox_post_load_wait_ms"
        ),
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    @field_validator("log_level")
    @classmethod
    def validate_log_level(cls, value: str) -> str:
        normalized = value.upper()
        if normalized not in logging.getLevelNamesMapping():
            raise ValueError("LOG_LEVEL must be a valid Python logging level")
        return normalized


@lru_cache
def get_settings() -> Settings:
    return Settings()
