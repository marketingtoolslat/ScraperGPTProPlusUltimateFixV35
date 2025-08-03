
from fastapi import FastAPI, Request
from playwright.sync_api import sync_playwright

app = FastAPI()

@app.get("/")
async def scrape_facebook(request: Request):
    url = request.query_params.get("url", "")
    if not url:
        return {"error": "Missing 'url' query parameter."}

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            page.goto(url, timeout=60000)
            page.wait_for_timeout(3000)  # Let page load
            content = page.content()
            browser.close()
        return {"html": content}
    except Exception as e:
        return {"error": str(e)}
