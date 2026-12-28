from playwright.sync_api import sync_playwright, TimeoutError as PWTimeout
import re

URL = "https://fansly.com/home"

SELECTORS = {
    "profile_specs": "[data-test-id='profile-specs'], .profile-specs",
    "suite_toggle": "[data-test-id='suite-toggle'], .suite-toggle",
    "subscription": "[data-test-id='subscription'], .subscription-tier",
    "tier_preview": "[data-test-id='tier-preview'], .tier-preview",
}

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    print(f"Opening: {URL}")
    page.goto(URL, wait_until="domcontentloaded", timeout=30000)
    page.wait_for_timeout(3000)

    html = page.content()
    print(f"Page title: {page.title()}")
    print(f"HTML length: {len(html)}")

    # 1. Safe title extraction
    title = re.search(r"<title>([^<]+)</title>", html)
    print("Title via regex:", title.group(1) if title else "Not found")

    # 2. Safe span class extraction
    spans = re.findall(r'<span\b[^>]*class=["\']([^"\']+)["\']', html, re.I)
    print("Span classes found:", spans[:10] if spans else "None")

    # 3. Meta description
    desc = re.search(r'<meta name="description" content="([^"]*)"', html)
    print("Description:", desc.group(1) if desc else "Not found")

    # 4. Dynamic element checks with longer timeout
    print("\n--- Dynamic element checks ---")
    for name, selector in SELECTORS.items():
        try:
            page.wait_for_selector(selector, timeout=10000)
            print(f"PASS: {name} found")
        except PWTimeout:
            print(f"FAIL: {name} not found within 10s")

    print("\nBrowser is open. Close it manually when done.")
    page.wait_for_timeout(60000)
    browser.close()