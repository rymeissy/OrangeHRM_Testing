import re
from playwright.sync_api import expect

def test_dashboard_ui(auth_page):
    expect(auth_page).to_have_url(re.compile(r".*/dashboard"))

    header = auth_page.locator("//h6[contains(.,'Dashboard')]")
    expect(header).to_be_visible()

    menu = auth_page.locator("aside")
    expect(menu).to_be_visible()

    # Verify the presence of key dashboard widgets
    widgets = [
        "Time at Work",
        "My Actions",
        "Quick Launch",
        "Buzz Latest Posts",
        "Employees on Leave Today",
        "Employee Distribution by Sub Unit",
        "Employee Distribution by Location"
    ]
    for widget_text in widgets:
        widget = auth_page.locator(f"//div[contains(@class,'widget') and contains(., '{widget_text}')]").first
        expect(widget).to_be_visible(timeout=10000)