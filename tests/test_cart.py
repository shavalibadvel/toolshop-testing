from playwright.sync_api import expect
from pages.home_page import HomePage
from pages.product_page import ProductPage


def test_product_details_are_displayed(page, base_url):
    HomePage(page).open(base_url)
    product = ProductPage(page)
    product.open_first_product()
    expect(product.name).to_be_visible()
    expect(page.locator('[data-test="unit-price"]')).to_have_text("14.15")
    expect(page.locator('[data-test="product-description"]')).not_to_be_empty()
    expect(page.locator('[data-test="product-specs"]')).to_be_visible()


def test_add_product_to_cart(page, base_url):
    HomePage(page).open(base_url)
    product = ProductPage(page)
    product.open_first_product()
    product.add_to_cart()
    expect(page.get_by_text("Product added to shopping cart.", exact=False)).to_be_visible()


def test_add_multiple_quantity_to_cart(page, base_url):
    HomePage(page).open(base_url)
    product = ProductPage(page)
    product.open_first_product()
    product.set_quantity(2)
    product.add_to_cart()
    expect(page.get_by_text("Product added to shopping cart.", exact=False)).to_be_visible()
