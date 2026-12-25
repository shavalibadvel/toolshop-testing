# Practice Software Testing Playwright framework

A Python UI automation framework for the live [Practice Software Testing Toolshop](https://practicesoftwaretesting.com/). It uses pytest, Playwright's synchronous API, reusable page objects, accessible and `data-test` locators, and isolated browser contexts per test.

## Project layout

```text
pages/           Page objects for home, login, products, and cart
 tests/          User-flow and regression tests
conftest.py      Shared settings and automatic failure screenshots
artifacts/       Full-page PNG screenshots for failed test calls
```

## Setup

Python 3.9 or newer is supported by the current dependencies.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m playwright install chromium
cp .env.example .env
```

Set `BASE_URL` in `.env` to target another environment. Optional authenticated login coverage needs `TEST_USER_EMAIL` and `TEST_USER_PASSWORD`; the test is skipped when they are not configured.

## Run tests

```bash
pytest                         # Chromium, headless
pytest --html=reports/test-report.html --self-contained-html  # viewable HTML report
pytest -v                      # verbose test names
pytest --headed                # watch the browser
pytest --browser firefox       # run in Firefox (install it first)
pytest tests/test_home.py -v   # run one area
```

The suite checks the login form, invalid and missing credentials, home page navigation and product listing, search/no-result/reset, category/brand/eco checkboxes, name sorting, product details, unavailable stock, quantity controls, and cart additions.

## HTML report

Install dependencies with `python -m pip install -r requirements.txt`. Generate a standalone report with:

```bash
pytest -v --html=reports/test-report.html --self-contained-html
```

Open `reports/test-report.html` in a browser. The report contains the test outcome details and is self-contained.

## Failure artifacts

Every failed test call automatically writes a full-page PNG to `artifacts/`, named after the test. Pytest Playwright tracing is configured as `retain-on-failure`; trace ZIP files are kept in Playwright's `test-results/` output. Open a trace with:

```bash
python -m playwright show-trace test-results/<trace-file>.zip
```
