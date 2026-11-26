# Cricket Score Scraper

This project uses Playwright to capture cricket scores from online sources.

## Setup

1. Create and activate virtual environment:
```bash
python -m venv venv
venv\Scripts\Activate.ps1  # On Windows
# source venv/bin/activate  # On macOS/Linux
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Install Playwright browsers:
```bash
playwright install chromium
```

## Usage

Run the scraper:
```bash
python cricbuzz_score.py
```

The script will attempt to capture a cricket score screenshot and display relevant information.

## Note on Cricbuzz Access

Cricbuzz appears to block automated access attempts. The current implementation may not work due to anti-bot measures. Alternative sources or approaches would be needed for reliable scraping.