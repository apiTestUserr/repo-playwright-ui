from __future__ import annotations

from dataclasses import dataclass
import os
from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    base_url: str
    username: str
    password: str
    browser: str
    headless: bool
    slow_mo_ms: int
    timeout_ms: int


_settings: Settings | None = None


def _to_bool(value: str | None, default: bool = False) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "y", "on"}


def get_settings() -> Settings:
    global _settings
    if _settings is not None:
        return _settings

    # Load .env if present (safe in CI; no exception if missing)
    load_dotenv(override=False)

    base_url = os.getenv("BASE_URL", "https://www.saucedemo.com/")
    username = os.getenv("SAUCE_USERNAME", "standard_user")
    password = os.getenv("SAUCE_PASSWORD", "")
    browser = os.getenv("BROWSER", "chromium")
    headless = _to_bool(os.getenv("HEADLESS"), default=True)
    slow_mo_ms = int(os.getenv("SLOW_MO_MS", "0"))
    timeout_ms = int(os.getenv("TIMEOUT_MS", "10000"))

    _settings = Settings(
        base_url=base_url,
        username=username,
        password=password,
        browser=browser,
        headless=headless,
        slow_mo_ms=slow_mo_ms,
        timeout_ms=timeout_ms,
    )
    return _settings
