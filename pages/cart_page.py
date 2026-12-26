from playwright.sync_api import Page, expect

class CartPage:
    path = "/checkout"

    def __init__(self, page: Page):
        self.page = page
        self.steps = page.get_by_role("listitem")
        self.first_step = self.steps.first

    def url(self, base_url: str) -> str:
        return base_url.rstrip("/") + self.path

    def open(self, base_url: str):
        self.page.goto(self.url(base_url))

    def item_rows(self):
        return self.page.locator("tbody tr")
