from playwright.sync_api import expect
from pages.home_page import HomePage


def test_home_page_shows_products_and_primary_navigation(page, base_url):
    home = HomePage(page)
    home.open(base_url)
    expect(page.locator('[data-test="nav-home"]')).to_be_visible()
    expect(page.locator('[data-test="nav-sign-in"]')).to_be_visible()
    expect(home.products()).to_have_count(9)
    expect(page.locator('[data-test="product-price"]').first).to_contain_text("$")


def test_search_returns_matching_product(page, base_url):
    home = HomePage(page)
    home.open(base_url)
    home.search_for("hammer")
    expect(home.products().first).to_contain_text("Hammer")
    expect(home.products()).not_to_have_count(0)


def test_search_with_no_match_shows_empty_state(page, base_url):
    home = HomePage(page)
    home.open(base_url)
    home.search_for("no-product-matches-this-query")
    expect(home.products()).to_have_count(0)
    expect(page.get_by_text("There are no products found", exact=False)).to_be_visible()


def test_search_reset_restores_product_list(page, base_url):
    home = HomePage(page)
    home.open(base_url)
    home.search_for("hammer")
    expect(home.products().first).to_contain_text("Hammer")
    home.reset_search()
    expect(home.products()).to_have_count(9)


def test_category_checkbox_filters_product_list(page, base_url):
    home = HomePage(page)
    home.open(base_url)
    category = page.get_by_role("checkbox", name="Hammer", exact=True)
    category.check()
    expect(category).to_be_checked()
    expect(home.products()).not_to_have_count(0)
    expect(home.products().first).to_contain_text("Hammer")


def test_brand_checkbox_filters_product_list(page, base_url):
    home = HomePage(page)
    home.open(base_url)
    brand = page.get_by_role("checkbox", name="ForgeFlex Tools", exact=True)
    brand.check()
    expect(brand).to_be_checked()
    expect(home.products()).not_to_have_count(0)
    expect(page.get_by_text("ForgeFlex Tools", exact=False).first).to_be_visible()


def test_eco_friendly_checkbox_can_be_enabled(page, base_url):
    home = HomePage(page)
    home.open(base_url)
    eco = page.locator('[data-test="eco-friendly-filter"]')
    eco.check()
    expect(eco).to_be_checked()
    expect(home.products()).not_to_have_count(0)


def test_sort_products_by_name_ascending(page, base_url):
    home = HomePage(page)
    home.open(base_url)
    page.locator('[data-test="sort"]').select_option(label="Name (A - Z)")
    expect(home.products().first).to_have_text("Adjustable Wrench")
    names = [name.strip() for name in home.products().all_text_contents()]
    assert names == sorted(names, key=str.casefold)
