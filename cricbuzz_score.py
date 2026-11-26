"""Week 1 Day 3 Task 1 - Capture IPL cricket scores with Playwright."""

from pathlib import Path
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError

# Using LiveScore.in for IPL matches
URL = "https://www.livescore.in/cricket/india/ipl/#/C6Bm9G7U/standings/overall/"
SCREENSHOT = Path(__file__).with_name("score.png")

# Selectors for LiveScore.in page
SCORE_SELECTORS = [
    ".match-time",
    ".team-name",
    ".score-text",
    ".match-status",
    "[data-testid='match-card-title']",
    ".live-score",
    ".current-score"
]


def first_visible_score(page, timeout_ms=12000):
    """Return text from the first usable score/match locator, or None."""
    for selector in SCORE_SELECTORS:
        locator = page.locator(selector).first
        try:
            locator.wait_for(state="visible", timeout=timeout_ms)
            text = locator.inner_text().strip()
            if text:
                return text, selector
        except PlaywrightTimeoutError:
            continue
    return None, None


def main(headless=True):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless)
        page = browser.new_page(viewport={"width": 1440, "height": 1000})
        
        # Set user agent to avoid bot detection
        page.set_extra_http_headers({
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        })
        
        try:
            page.goto(URL, wait_until="domcontentloaded", timeout=30000)
            
            # Get title for debugging
            title = page.title()
            print(f"Page title: {title}")
            
            score, selector = first_visible_score(page)

            if score:
                print(f"Latest IPL match info: {score}")
                print(f"Matched selector: {selector}")
            else:
                print("No live IPL match information found on the page.")

            page.screenshot(path=str(SCREENSHOT), full_page=True)
            print(f"Saved screenshot: {SCREENSHOT.name}")
        except PlaywrightTimeoutError:
            print("LiveScore.in did not finish loading within 30 seconds.")
            page.screenshot(path=str(SCREENSHOT), full_page=True)
            print(f"Saved diagnostic screenshot: {SCREENSHOT.name}")
        finally:
            browser.close()


if __name__ == "__main__":
    # Change to False for the assignment's first headed test run.
    main(headless=True)
