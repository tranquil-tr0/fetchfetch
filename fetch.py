import json

from markdownify import markdownify

COOKIES_FILE = "www.ebay.com.cookies.json"
START_URL = "https://www.google.com/"
# time to wait for page to load
# TODO: consider better solution
WAIT_MS = 5000


def load_raw_cookies(path: str) -> list[dict]:
    """Load cookies from a Playwright/Camoufox-style JSON export."""
    with open(path, "r") as f:
        return json.load(f)


def output_markdown(html: str, _url: str) -> None:
    """Convert rendered HTML to Markdown and print it to stdout."""
    print(markdownify(html))
