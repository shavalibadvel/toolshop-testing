import os
import pytest
from playwright.sync_api import expect
from pages.login_page import LoginPage


def test_login_page_loads_with_form_controls(page, base_url):
    login = LoginPage(page)
    login.open(base_url)
    expect(page.get_by_role("heading", name="Login")).to_be_visible()
    expect(login.email).to_be_visible()
    expect(login.password).to_be_visible()
    expect(login.submit).to_be_enabled()
    expect(page.locator('[data-test="register-link"]')).to_be_visible()
    expect(page.locator('[data-test="forgot-password-link"]')).to_be_visible()


def test_login_rejects_invalid_credentials(page, base_url):
    login = LoginPage(page)
    login.open(base_url)
    login.login("invalid@example.com", "wrong-password")
    expect(page.get_by_text("Invalid email or password", exact=True)).to_be_visible()
    expect(page).to_have_url("https://practicesoftwaretesting.com/auth/login")


def test_login_requires_email_and_password(page, base_url):
    login = LoginPage(page)
    login.open(base_url)
    login.submit.click()
    expect(login.email).to_have_attribute("aria-invalid", "true")
    expect(login.password).to_have_attribute("aria-invalid", "true")


@pytest.mark.skipif(not (os.getenv("TEST_USER_EMAIL") and os.getenv("TEST_USER_PASSWORD")), reason="Set TEST_USER_EMAIL and TEST_USER_PASSWORD for authenticated login")
def test_login_with_configured_account(page, base_url):
    login = LoginPage(page)
    login.open(base_url)
    login.login(os.environ["TEST_USER_EMAIL"], os.environ["TEST_USER_PASSWORD"])
    expect(page).to_have_url("**/account")
