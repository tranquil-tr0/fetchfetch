import io
import json

from markitdown import MarkItDown

COOKIES_FILE = "www.ebay.com.cookies.json"
START_URL = "https://www.google.com/"
# time to wait for page to load
# TODO: consider better solution
WAIT_MS = 5000


def load_raw_cookies(path: str) -> list[dict]:
    """Load cookies from a Playwright/Camoufox-style JSON export."""
    with open(path, "r") as f:
        return json.load(f)


def output_markdown(html: str, url: str) -> None:
    """Convert rendered HTML to Markdown and print it to stdout."""
    md = MarkItDown()
    result = md.convert_stream(
        io.BytesIO(html.encode("utf-8")),
        file_extension=".html",
        url=url,
    )
    print(result.markdown)
