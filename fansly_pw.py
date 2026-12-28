from playwright.sync_api import sync_playwright
import re

URL = "https://fansly.com/home"

with sync_playwright() as p:
    # headless=False means browser window will actually open on screen
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    print(f"Opening: {URL}")
    page.goto(URL, wait_until="domcontentloaded", timeout=30000)

    # wait for the page to settle
    page.wait_for_timeout(3000)

    html = page.content()
    print(f"Page title: {page.title()}")
    print(f"HTML length: {len(html)}")

    # 1. Safe title extraction
    title = re.search(r"<title>([^<]+)</title>", html)
    print("Title via regex:", title.group(1) if title else "Not found")

    # 2. Safe span class extraction (uses [^>] instead of .*)
    spans = re.findall(r'<span\b[^>]*class=["\']([^"\']+)["\']', html, re.I)
    print("Span classes found:", spans[:10] if spans else "None")

    # 3. Meta description
    desc = re.search(r'<meta name="description" content="([^"]*)"', html)
    print("Description:", desc.group(1) if desc else "Not found")

    # keep browser open so you can see it
    print("\nBrowser is open. Close it manually when done.")
    page.wait_for_timeout(60000)

    browser.close()