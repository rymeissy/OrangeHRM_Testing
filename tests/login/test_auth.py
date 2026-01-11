import re
from playwright.sync_api import Page, expect

def test_login_with_invalid_credentials(page: Page):
    # Enter invalid username and password
    page.fill("input[name='username']", "ApaIni")
    page.fill("input[name='password']", "PasswordSalah")

    # Click the login button
    page.click("button[type='submit']")

    # Verify error message is displayed
    error_message = page.locator("div[role='alert']")
    expect(error_message).to_be_visible()
    expect(error_message).to_have_text("Invalid credentials")

def test_login_with_empty_credentials(page: Page):
    page.click("button[type='submit']")

    # Cari container yang memiliki teks 'Username', lalu cari span 'Required' di dalamnya
    username_error = page.locator(".oxd-input-group").filter(has_text="Username").locator("span")

    # Cari container yang memiliki teks 'Password', lalu cari span 'Required' di dalamnya
    password_error = page.locator(".oxd-input-group").filter(has_text="Password").locator("span")

    expect(username_error).to_have_text("Required")
    expect(password_error).to_have_text("Required")


def test_login_with_valid_credentials(page: Page):
    # Enter valid username and password
    page.fill("input[name='username']", "Admin")
    page.fill("input[name='password']", "admin123")

    # Click the login button
    page.click("button[type='submit']")

    # Verify successful login by checking the URL and presence of dashboard elements
    expect(page).to_have_url(re.compile(r".*/dashboard"))
    dashboard_header = page.locator("h6:has-text('Dashboard')")
    expect(dashboard_header).to_be_visible()
