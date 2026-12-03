"""Shared configuration for the training project."""

import os
from pathlib import Path

BASE_URL = os.getenv(
    "BASE_URL", "https://the-internet.herokuapp.com"
).rstrip("/")
BROWSER = os.getenv("BROWSER", "chrome").lower()
TIMEOUT = float(os.getenv("WAIT_TIMEOUT", "10"))
PAGE_TIMEOUT = float(os.getenv("PAGE_TIMEOUT", "40"))
HEADLESS = os.getenv("HEADLESS", "1") == "1"
WIDTH, HEIGHT = 1440, 1000
ARTIFACTS = Path(os.getenv("ARTIFACTS_DIR", "artifacts")).resolve()
DOWNLOAD_ROOT = os.getenv("DOWNLOAD_ROOT")
UPLOAD_ROOT = os.getenv("UPLOAD_ROOT")
