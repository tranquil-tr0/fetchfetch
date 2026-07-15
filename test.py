import json
import io
from markitdown import MarkItDown
from camoufox.sync_api import Camoufox

with open("www.ebay.com.cookies.json", "r") as f:
    cookies = json.load(f)
    
# Launch Camoufox with specific fingerprint targets
with Camoufox(headless=True, block_images=False) as browser:
    context = browser.new_context(ignore_https_errors=True)
    context.add_cookies(cookies)
    geoip=True
    page = context.new_page()
    
    # page.goto("https://www.ebay.com/itm/184439551330")
    page.goto("https://www.google.com/")
    page.wait_for_timeout(5000) # Keep open to read the UI

    # Convert the rendered page to Markdown and print to stdout
    html = page.content()
    md = MarkItDown()
    result = md.convert_stream(
        io.BytesIO(html.encode("utf-8")),
        file_extension=".html",
        url=page.url,
    )
    print(result.markdown)
