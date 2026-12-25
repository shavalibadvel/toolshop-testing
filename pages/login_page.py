from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.email = page.locator('[data-test="email"]')
        self.password = page.locator('[data-test="password"]')
        self.submit = page.locator('[data-test="login-submit"]')

    def open(self, base_url: str):
        self.page.goto(base_url.rstrip("/") + "/auth/login")

    def login(self, email: str, password: str):
        self.email.fill(email)
        self.password.fill(password)
        self.submit.click()
