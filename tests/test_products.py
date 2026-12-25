from playwright.sync_api import expect
from pages.home_page import HomePage
from pages.product_page import ProductPage


def test_product_listing_links_open_detail_pages(page, base_url):
    home = HomePage(page)
    home.open(base_url)
    first_name = home.products().first.inner_text()
    home.products().first.click()
    assert page.url.startswith(base_url.rstrip("/") + "/product/")
    expect(page.locator('[data-test="product-name"]')).to_have_text(first_name)


def test_out_of_stock_product_is_marked_and_unavailable_for_cart(page, base_url):
    HomePage(page).open(base_url)
    page.get_by_role("link", name="Long Nose Pliers", exact=False).click()
    expect(page.get_by_text("Out of stock", exact=True)).to_be_visible()
    expect(page.locator('[data-test="add-to-cart"]')).to_be_disabled()


def test_product_quantity_controls(page, base_url):
    HomePage(page).open(base_url)
    product = ProductPage(page)
    product.open_first_product()
    expect(product.quantity).to_have_value("1")
    page.locator('[data-test="increase-quantity"]').click()
    expect(product.quantity).to_have_value("2")
    page.locator('[data-test="decrease-quantity"]').click()
    expect(product.quantity).to_have_value("1")
