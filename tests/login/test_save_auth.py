import re
from pathlib import Path

from playwright.sync_api import expect

from conftest import AUTH_STATE


def test_save_login_state(page, context):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    page.fill("input[name='username']", "Admin")
    page.fill("input[name='password']", "admin123")
    page.click("button[type='submit']")

    # Tunggu sampai benar-benar masuk dashboard
    expect(page).to_have_url(re.compile(r".*/dashboard"), timeout=15000)

    # Simpan cookie + session login
    context.storage_state(path=Path(str(AUTH_STATE)))

    context.close()
