from playwright.sync_api import Page


class ForgotPasswordPage:
    path = "/auth/forgot-password"

    def __init__(self, page: Page):
        self.page = page
        self.heading = page.get_by_role("heading", name="Forgot password")
        self.email = page.locator('[data-test="email"]')
        self.submit = page.locator('[data-test="forgot-password-submit"]')

    def url(self, base_url: str) -> str:
        return base_url.rstrip("/") + self.path

    def open(self, base_url: str):
        self.page.goto(self.url(base_url))
