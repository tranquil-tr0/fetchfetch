import asyncio
import nodriver as uc
from nodriver.cdp import network

from common import (
    COOKIES_FILE,
    START_URL,
    WAIT_MS,
    load_raw_cookies,
    output_markdown,
)


def to_cookie_params(raw: list[dict]) -> list[network.CookieParam]:
    """Convert raw (Playwright/Camoufox-style) cookies into nodriver
    ``cdp.network.CookieParam`` objects."""
    cookies = []
    for c in raw:
        # A non-positive expiry means a session cookie (no expiry in CDP).
        expires = c.get("expires")
        if expires is None or expires <= 0:
            expires = None
        else:
            expires = network.TimeSinceEpoch(expires)

        cookies.append(
            network.CookieParam(
                name=c["name"],
                value=c["value"],
                domain=c.get("domain"),
                path=c.get("path", "/"),
                secure=c.get("secure", False),
                http_only=c.get("httpOnly", False),
                expires=expires,
            )
        )
    return cookies


async def main() -> None:
    browser = await uc.start(headless=True, sandbox=False)

    await browser.cookies.set_all(to_cookie_params(load_raw_cookies(COOKIES_FILE)))

    page = await browser.get(START_URL)
    await page.sleep(WAIT_MS / 1000)  # keep open briefly to let the page render

    output_markdown(await page.get_content(), page.url)

    browser.stop()


if __name__ == "__main__":
    asyncio.run(main())
