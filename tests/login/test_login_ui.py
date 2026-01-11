import re
from playwright.sync_api import Page, expect

def test_login_ui(page: Page):
    # Verify the URL
    expect(page).to_have_url(re.compile(r".*/auth/login"))

    # Verify the presence of the logo
    logo = page.locator("img[alt='company-branding']")
    expect(logo).to_be_visible()

    # Verify the presence of username and password fields
    username_field = page.locator("input[name='username']")
    password_field = page.locator("input[name='password']")
    expect(username_field).to_be_visible()
    expect(password_field).to_be_visible()

    # Verify the presence of the login button
    login_button = page.locator("button[type='submit']")
    expect(login_button).to_be_visible()

    # Verify the presence of the "Forgot your password?" link
    forgot_password_link = page.locator("text=Forgot your password?")
    expect(forgot_password_link).to_be_visible()