from playwright.sync_api import Page


class RegistrationPage:
    path = "/auth/register"

    def __init__(self, page: Page):
        self.page = page
        self.heading = page.get_by_role("heading", name="Customer registration")
        self.first_name = page.locator('[data-test="first-name"]')
        self.last_name = page.locator('[data-test="last-name"]')
        self.date_of_birth = page.locator('[data-test="dob"]')
        self.country = page.locator('[data-test="country"]')
        self.postal_code = page.get_by_label("Postal code")
        self.house_number = page.get_by_label("House number")
        self.street = page.get_by_label("Street")
        self.city = page.get_by_label("City")
        self.state = page.get_by_label("State")
        self.phone = page.get_by_label("Phone")
        self.email = page.locator('[data-test="email"]')
        self.password = page.locator('[data-test="password"]')
        self.submit = page.locator('[data-test="register-submit"]')

    def url(self, base_url: str) -> str:
        return base_url.rstrip("/") + self.path

    def open(self, base_url: str):
        self.page.goto(self.url(base_url))
