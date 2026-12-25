from playwright.sync_api import Page, expect

class CartPage:
    def __init__(self, page: Page):
        self.page = page

    def open(self, base_url: str):
        self.page.goto(base_url.rstrip("/") + "/checkout")

    def item_rows(self):
        return self.page.locator("tbody tr")
