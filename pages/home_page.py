from playwright.sync_api import Page, expect

class HomePage:
    """Actions and useful locators for the product listing page."""
    def __init__(self, page: Page):
        self.page = page
        self.search = page.locator('[data-test="search-query"]')
        self.product_names = page.locator('[data-test="product-name"]')
        self.contact_link = page.locator('[data-test="nav-contact"]')

    def open(self, base_url: str):
        self.page.goto(base_url)
        expect(self.page.get_by_role("heading", name="Practice Software Testing - Toolshop")).to_be_visible()
        expect(self.product_names.first).to_be_visible()

    def search_for(self, term: str):
        self.search.fill(term)
        self.page.locator('[data-test="search-submit"]').click()

    def reset_search(self):
        self.page.locator('[data-test="search-reset"]').click()

    def filter_checkbox(self, label: str):
        self.page.get_by_role("checkbox", name=label, exact=True).check()

    def products(self):
        return self.product_names

    def open_contact(self):
        self.contact_link.click()
