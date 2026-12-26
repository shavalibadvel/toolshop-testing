"""Coverage for registration, password recovery, contact, and cart pages."""
from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.contact_page import ContactPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.registration_page import RegistrationPage


def test_registration_page_opens_from_login(page, base_url):
    login = LoginPage(page)
    registration = RegistrationPage(page)
    login.open(base_url)
    login.register_link.click()
    expect(page).to_have_url(registration.url(base_url))
    expect(registration.heading).to_be_visible()


def test_registration_form_shows_identity_fields(page, base_url):
    registration = RegistrationPage(page)
    registration.open(base_url)
    for field in (registration.first_name, registration.last_name, registration.date_of_birth):
        expect(field).to_be_visible()


def test_registration_form_shows_address_fields(page, base_url):
    registration = RegistrationPage(page)
    registration.open(base_url)
    for field in (registration.country, registration.postal_code, registration.house_number,
                  registration.street, registration.city, registration.state, registration.phone):
        expect(field).to_be_visible()


def test_registration_form_shows_account_fields(page, base_url):
    registration = RegistrationPage(page)
    registration.open(base_url)
    expect(registration.email).to_be_visible()
    expect(registration.password).to_be_visible()
    expect(registration.submit).to_be_enabled()


def test_registration_requires_first_name(page, base_url):
    registration = RegistrationPage(page)
    registration.open(base_url)
    registration.submit.click()
    expect(registration.first_name).to_have_attribute("aria-invalid", "true")


def test_registration_requires_email(page, base_url):
    registration = RegistrationPage(page)
    registration.open(base_url)
    registration.submit.click()
    expect(registration.email).to_have_attribute("aria-invalid", "true")


def test_registration_requires_password(page, base_url):
    registration = RegistrationPage(page)
    registration.open(base_url)
    registration.submit.click()
    expect(registration.password).to_have_attribute("aria-invalid", "true")


def test_forgot_password_link_opens_recovery_page(page, base_url):
    login = LoginPage(page)
    recovery = ForgotPasswordPage(page)
    login.open(base_url)
    login.forgot_password_link.click()
    expect(page).to_have_url(recovery.url(base_url))
    expect(recovery.heading).to_be_visible()


def test_password_recovery_has_email_field(page, base_url):
    recovery = ForgotPasswordPage(page)
    recovery.open(base_url)
    expect(recovery.email).to_be_visible()


def test_password_recovery_email_field_is_email_type(page, base_url):
    recovery = ForgotPasswordPage(page)
    recovery.open(base_url)
    expect(recovery.email).to_have_attribute("type", "email")


def test_password_recovery_requires_email(page, base_url):
    recovery = ForgotPasswordPage(page)
    recovery.open(base_url)
    recovery.submit.click()
    expect(recovery.email).to_have_attribute("aria-invalid", "true")


def test_contact_page_opens_from_navigation(page, base_url):
    home = HomePage(page)
    contact = ContactPage(page)
    home.open(base_url)
    home.open_contact()
    expect(page).to_have_url(contact.url(base_url))
    expect(contact.heading).to_be_visible()


def test_contact_form_shows_name_and_email(page, base_url):
    contact = ContactPage(page)
    contact.open(base_url)
    for field in (contact.first_name, contact.last_name, contact.email):
        expect(field).to_be_visible()


def test_contact_form_shows_subject_and_message(page, base_url):
    contact = ContactPage(page)
    contact.open(base_url)
    expect(contact.subject).to_be_visible()
    expect(contact.message).to_be_visible()


def test_contact_form_message_is_multiline(page, base_url):
    contact = ContactPage(page)
    contact.open(base_url)
    expect(contact.message).to_have_js_property("tagName", "TEXTAREA")


def test_contact_form_submit_is_available(page, base_url):
    contact = ContactPage(page)
    contact.open(base_url)
    expect(contact.submit).to_be_enabled()


def test_checkout_opens_on_cart_step(page, base_url):
    cart = CartPage(page)
    cart.open(base_url)
    expect(page).to_have_url(cart.url(base_url))
    expect(cart.first_step).to_be_visible()


def test_checkout_shows_all_steps(page, base_url):
    cart = CartPage(page)
    cart.open(base_url)
    expect(cart.steps).to_have_count(4)


def test_empty_cart_has_no_product_rows(page, base_url):
    cart = CartPage(page)
    cart.open(base_url)
    expect(cart.item_rows()).to_have_count(0)


def test_cart_page_displays_cart_step(page, base_url):
    cart = CartPage(page)
    cart.open(base_url)
    expect(cart.steps.last).to_be_visible()
