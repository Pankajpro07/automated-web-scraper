# Automated Web Scraper with Scheduler

A Python project that collects data from websites periodically, stores records in SQLite, and exports them to CSV. It supports:
- **BeautifulSoup** for parsing HTML
- **Selenium** for JavaScript-rendered/dynamic pages
- **Celery + Celery Beat** for background jobs and periodic scheduling
- **SQLite** for persistent storage
- A simple command-line interface and configurable CSS selectors

> Use this project only on websites you own or are authorized to scrape. Respect robots.txt, terms of service, rate limits, and privacy laws. Do not bypass logins, CAPTCHAs, paywalls, or access controls.

## Example project flow

1. Configure a target URL and CSS selectors in `.env`.
2. Run a scrape manually, or schedule it with Celery Beat.
3. Extract title, URL, text, and optional fields.
4. Save results to SQLite (duplicates are ignored by URL).
5. Export stored records to `exports/scraped_data.csv`.

## Project structure

```text
automated_web_scraper/
├── scraper/
│   ├── __init__.py
│   ├── config.py
│   ├── browser.py
│   ├── parser.py
│   ├── database.py
│   ├── service.py
│   ├── tasks.py
│   └── cli.py
├── tests/
│   └── test_parser.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 1. Requirements

- Python 3.10+
- Google Chrome or Chromium (for Selenium mode)
- Redis (for Celery broker)

## 2. Install

```bash
git clone https://github.com/YOUR-USERNAME/automated-web-scraper.git
cd automated-web-scraper

python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
copy .env.example .env
```

Edit `.env` and set the website URL and selectors.

## 3. Configure target website

The default configuration uses the safe practice website `https://quotes.toscrape.com/`.

```env
SCRAPER_URL=https://quotes.toscrape.com/
SCRAPER_MODE=beautifulsoup
ITEM_SELECTOR=.quote
TITLE_SELECTOR=.text
LINK_SELECTOR=a
TEXT_SELECTOR=.text
WAIT_SECONDS=3
DATABASE_PATH=data/scraper.db
CSV_PATH=exports/scraped_data.csv
```

Selectors are CSS selectors. For a different website, inspect its HTML and change these selectors. The scraper records each selected item's title/text, link, source page, and scrape timestamp.

## 4. Run a scrape

```bash
python -m scraper.cli scrape
```

For a JavaScript-rendered page, set `SCRAPER_MODE=selenium` in `.env`, ensure Chrome is installed, then run the same command. Selenium uses Chrome's headless mode and waits for the page to load.

## 5. Export to CSV

```bash
python -m scraper.cli export
```

The CSV is written to the configured `CSV_PATH`.

## 6. Schedule with Celery

Start Redis locally (example with Docker):

```bash
docker run --name scraper-redis -p 6379:6379 -d redis
```

In one terminal, start the worker:

```bash
celery -A scraper.tasks:app worker --loglevel=INFO
```

In another terminal, start Celery Beat:

```bash
celery -A scraper.tasks:app beat --loglevel=INFO
```

By default, Beat runs the scrape every 30 minutes. Change `SCRAPE_INTERVAL_MINUTES` in `.env` to customize it. After each scheduled scrape, the task stores data and refreshes the CSV export.

## 7. Tests

```bash
python -m unittest discover -s tests -v
```

## 8. GitHub submission

```bash
git init
git add .
git commit -m "Initial automated web scraper project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/automated-web-scraper.git
git push -u origin main
```

## Features / future improvements

- Add pagination support for a specific target site
- Add retry/backoff and scrape history dashboard
- Add PostgreSQL support for larger datasets
- Add Docker Compose for worker, Beat, and Redis
- Add a web dashboard using Flask or Streamlit
