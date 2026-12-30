"""Offline browser checks with synthetic orders. Run python test.py."""
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as engine:
    browser = engine.chromium.launch()
    page = browser.new_page(viewport={"width": 360, "height": 780})
    errors, requests = [], []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("request", lambda req: requests.append(req.url) if req.url.startswith("http") else None)
    page.goto(Path("index.html").resolve().as_uri())
    page.set_default_timeout(3000)
    page.click("#demo")
    assert page.locator("article").count() == 3
    assert page.evaluate("document.body.scrollWidth <= innerWidth")
    page.select_option("#language", "Hinglish")
    page.locator("article button").first.click()
    assert "Namaste" in page.input_value("#message") and page.is_disabled("#send")
    page.click("#close")
    page.on("dialog", lambda dialog: dialog.accept())

    def upload(data):
        page.set_input_files("#file", {"name": "orders.csv", "mimeType": "text/csv", "buffer": data})

    header = page.evaluate("example.split('\\n')[0]")
    row = '#44,"Test, Customer",+91 90000 00000,COD,1200,INR,pending,unfulfilled,'
    invalid = ["paid", "cancelled", "fulfilled", "card", "usd"]
    variants = [row.replace("pending", "paid"), row+"2026-01-01",
                row.replace("unfulfilled", "fulfilled"), row.replace("COD", "Card"),
                row.replace("INR", "USD")]
    rows = [header, row, row] + [r.replace("#44", key) for key, r in zip(invalid, variants)]
    upload("\r\n".join(rows).encode())
    page.get_by_text("Test, Customer", exact=False).wait_for()
    assert page.locator("article").count() == 1
    page.evaluate("window.open = url => {window.draftURL = url}")
    page.click("article button")
    page.click("#send")
    assert page.evaluate("window.draftURL.startsWith('https://wa.me/919000000000?text=')")
    page.select_option("article select", "Confirmed")
    with page.expect_download() as download:
        page.click("#save")
    saved = download.value.path().read_bytes()
    page.reload()
    upload(saved)
    page.locator("article").wait_for()
    assert page.input_value("article select") == "Confirmed"
    page.select_option("#filter", "Pending")
    assert page.locator("article").count() == 0
    upload(b"bad data")
    page.get_by_text("Missing column:", exact=False).wait_for()
    assert page.evaluate("orders.length === 1")
    assert page.evaluate("""progress([{...orders[0],name:'=1+1'}]).includes("'=1+1")""")
    assert not errors and not requests, (errors, requests)
    browser.close()
    print("COD browser checks passed")
