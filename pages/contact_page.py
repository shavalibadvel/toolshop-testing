from playwright.sync_api import Page


class ContactPage:
    path = "/contact"

    def __init__(self, page: Page):
        self.page = page
        self.heading = page.get_by_role("heading", name="Contact")
        self.first_name = page.locator('[data-test="first-name"]')
        self.last_name = page.locator('[data-test="last-name"]')
        self.email = page.locator('[data-test="email"]')
        self.subject = page.locator('[data-test="subject"]')
        self.message = page.locator('[data-test="message"]')
        self.submit = page.locator('[data-test="contact-submit"]')

    def url(self, base_url: str) -> str:
        return base_url.rstrip("/") + self.path

    def open(self, base_url: str):
        self.page.goto(self.url(base_url))
