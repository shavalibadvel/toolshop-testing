"""Shared pytest fixtures and failure artifacts for the shop UI suite."""
from __future__ import annotations

import os
from pathlib import Path
from typing import Generator

import pytest
from dotenv import load_dotenv
from playwright.sync_api import Page

load_dotenv()
BASE_URL = os.getenv("BASE_URL", "https://practicesoftwaretesting.com/").rstrip("/") + "/"
ARTIFACTS_DIR = Path(os.getenv("TEST_ARTIFACTS_DIR", "artifacts"))


@pytest.fixture(scope="session")
def base_url() -> str:
    return BASE_URL


@pytest.fixture(autouse=True)
def configure_page(page: Page, browser_context_args) -> Generator[None, None, None]:
    page.set_default_timeout(10_000)
    page.set_default_navigation_timeout(30_000)
    yield


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Capture a full-page screenshot and trace when a browser test fails."""
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return

    page = item.funcargs.get("page")
    if page is None or page.is_closed():
        return

    ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)
    test_name = item.nodeid.replace("::", "_").replace("/", "_").replace("[", "_").replace("]", "")
    screenshot_path = ARTIFACTS_DIR / f"{test_name}.png"
    try:
        page.screenshot(path=str(screenshot_path), full_page=True, animations="disabled")
        report.sections.append(("failure screenshot", str(screenshot_path.resolve())))
    except Exception as exc:  # preserve the original failure if browser teardown has begun
        report.sections.append(("failure screenshot error", str(exc)))
