from camoufox.sync_api import Camoufox

from common import COOKIES_FILE, START_URL, WAIT_MS, load_raw_cookies, output_markdown


cookies = load_raw_cookies(COOKIES_FILE)

with Camoufox(headless=True, block_images=False) as browser:
    context = browser.new_context(ignore_https_errors=True)
    context.add_cookies(cookies)
    page = context.new_page()

    page.goto(START_URL)
    page.wait_for_timeout(WAIT_MS)

    output_markdown(page.content(), page.url)
