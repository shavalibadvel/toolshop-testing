from playwright.sync_api import Page

class LoginPage:
    path = "/auth/login"

    def __init__(self, page: Page):
        self.page = page
        self.email = page.locator('[data-test="email"]')
        self.password = page.locator('[data-test="password"]')
        self.submit = page.locator('[data-test="login-submit"]')
        self.register_link = page.locator('[data-test="register-link"]')
        self.forgot_password_link = page.locator('[data-test="forgot-password-link"]')

    def open(self, base_url: str):
        self.page.goto(self.url(base_url))

    def url(self, base_url: str) -> str:
        return base_url.rstrip("/") + self.path

    def login(self, email: str, password: str):
        self.email.fill(email)
        self.password.fill(password)
        self.submit.click()
