from playwright.sync_api import Page, expect

class ProductPage:
    def __init__(self, page: Page):
        self.page = page
        self.name = page.locator('[data-test="product-name"]')
        self.quantity = page.locator('[data-test="quantity"]')
        self.add_button = page.locator('[data-test="add-to-cart"]')

    def open_first_product(self):
        self.page.locator('[data-test="product-name"]').first.click()
        expect(self.add_button).to_be_visible()
        expect(self.quantity).to_be_visible()

    def add_to_cart(self):
        self.add_button.click()

    def set_quantity(self, value: int):
        self.quantity.fill(str(value))
