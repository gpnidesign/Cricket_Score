# Cricket Score Scraper

Week 1 Day 3 Task 1 — a Python + Playwright script (`cricbuzz_score.py`) that captures IPL cricket scores and standings from LiveScore.in and saves a full-page screenshot to `score.png`.

## What Changed

- Switched the target source from Cricbuzz (which blocked automated access) to **LiveScore.in** (`https://www.livescore.in/cricket/india/ipl/#/C6Bm9G7U/standings/overall/`).
- Configured a `1440x1000` Chromium viewport and a custom `User-Agent` header.
- Added `first_visible_score()` to check fallback CSS/attribute selectors (`.match-time`, `.team-name`, `.score-text`, `.match-status`, `[data-testid='match-card-title']`, `.live-score`, `.current-score`) with a `12000` ms timeout per selector.
- Saves a full-page screenshot to `score.png` (including as a diagnostic screenshot if navigation times out after 30 seconds).

## Project Files

- `cricbuzz_score.py` — Playwright script that loads the LiveScore.in IPL page, checks for visible score/match selectors, and writes `score.png`.
- `requirements.txt` — Python dependencies (`playwright>=1.48.0`).
- `score.png` — Latest full-page screenshot captured from LiveScore.in (showing IPL Latest Scores and Standings).
- `.gitignore` — Ignores `venv/`, `.venv/`, `__pycache__/`, `*.pyc`, and `.DS_Store`.

## Setup

1. Create and activate a virtual environment:
   ```powershell
   python -m venv venv
   venv\Scripts\Activate.ps1  # On Windows
   # source venv/bin/activate  # On macOS/Linux
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Install the Playwright Chromium browser:
   ```bash
   playwright install chromium
   ```

## Usage

Run the script in headless mode:
```bash
python cricbuzz_score.py
```

To watch the browser during a headed test run, update `main(headless=True)` to `main(headless=False)` in `cricbuzz_score.py`.

## Sample Output

The script prints the page title, any matched score text/selector (or a notice if none of the selectors matched), and saves `score.png`:

![Captured IPL LiveScore.in page](score.png)
