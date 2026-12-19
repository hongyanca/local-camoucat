import os
from collections.abc import Generator

import pytest

os.environ.setdefault("API_KEY", "test-api-key")
os.environ.setdefault("REQUEST_TIMEOUT_SECONDS", "30")
os.environ.setdefault("MAX_URL_LENGTH", "2048")
os.environ.setdefault("ALLOW_PRIVATE_IPS", "false")
os.environ.setdefault("LOG_LEVEL", "INFO")
os.environ.setdefault("CAMOUCAT_HEADLESS", "virtual")
os.environ.setdefault("CAMOUCAT_WAIT_UNTIL", "networkidle")
os.environ.setdefault("CAMOUCAT_POST_LOAD_WAIT_MS", "0")

from app.config import get_settings
from app.main import app


@pytest.fixture(autouse=True)
def reset_state(monkeypatch: pytest.MonkeyPatch) -> Generator[None, None, None]:
    monkeypatch.setenv("API_KEY", "test-api-key")
    monkeypatch.setenv("REQUEST_TIMEOUT_SECONDS", "30")
    monkeypatch.setenv("MAX_URL_LENGTH", "2048")
    monkeypatch.setenv("ALLOW_PRIVATE_IPS", "false")
    monkeypatch.setenv("LOG_LEVEL", "INFO")
    monkeypatch.setenv("CAMOUCAT_HEADLESS", "virtual")
    monkeypatch.setenv("CAMOUCAT_WAIT_UNTIL", "networkidle")
    monkeypatch.setenv("CAMOUCAT_POST_LOAD_WAIT_MS", "0")
    monkeypatch.delenv("CAMOUFOX_HEADLESS", raising=False)
    monkeypatch.delenv("CAMOUFOX_WAIT_UNTIL", raising=False)
    monkeypatch.delenv("CAMOUFOX_POST_LOAD_WAIT_MS", raising=False)

    get_settings.cache_clear()
    app.dependency_overrides.clear()
    yield
    app.dependency_overrides.clear()
    get_settings.cache_clear()
