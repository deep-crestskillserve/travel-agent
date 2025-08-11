"""
Centralized configuration loader.

Loads environment variables from a .env file at the project root and exposes
typed constants for use across the codebase.
"""

from __future__ import annotations

import os
from typing import Optional

from dotenv import load_dotenv, find_dotenv


# Load variables from .env if present
load_dotenv(dotenv_path=find_dotenv(), override=True)


def get_env(name: str, default: Optional[str] = None) -> Optional[str]:
    """Return the environment variable value or a default if missing."""
    return os.getenv(name, default)


def require_env(name: str) -> str:
    """Return the environment variable value or raise if missing."""
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


# Public config values
SERPAPI_API_KEY: Optional[str] = get_env("SERPAPI_API_KEY")


