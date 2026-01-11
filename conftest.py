from pathlib import Path
import pytest
from playwright.sync_api import sync_playwright, BrowserContext, Browser

# Project root (adjust `.parents[1]` if conftest.py is inside a subfolder)
ROOT = Path(__file__).resolve().parent
TESTS_DIR = ROOT / "tests"
AUTH_DIR = TESTS_DIR / "auth"
AUTH_STATE = AUTH_DIR / "auth_state.json"

@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=False)
        yield browser
        browser.close()

@pytest.fixture(scope="function")
def context(browser: Browser):
    ctx = browser.new_context()
    yield ctx
    ctx.close()

@pytest.fixture(scope="function")
def page(context: BrowserContext):
    page = context.new_page()
    yield page
    page.close()

@pytest.fixture
def auth_page(browser):
    # use absolute path to storage state to avoid pytest cwd issues
    context = browser.new_context(storage_state=str(AUTH_STATE))
    page = context.new_page()
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index")
    yield page
    context.close()
