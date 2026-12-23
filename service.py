import requests
from scraper.browser import get_page_with_selenium
from scraper.config import settings
from scraper.parser import parse_items
from scraper.database import save_items, export_csv

def scrape_once() -> dict:
    if settings.mode == "selenium":
        html = get_page_with_selenium(settings.url, settings.wait_seconds)
    elif settings.mode == "beautifulsoup":
        response = requests.get(
            settings.url,
            timeout=20,
            headers={"User-Agent": "EducationalScraper/1.0 (respectful data collection)"}
        )
        response.raise_for_status()
        html = response.text
    else:
        raise ValueError("SCRAPER_MODE must be 'beautifulsoup' or 'selenium'")

    items = parse_items(
        html, settings.url, settings.item_selector,
        settings.title_selector, settings.link_selector, settings.text_selector
    )
    inserted = save_items(settings.database_path, items)
    exported = export_csv(settings.database_path, settings.csv_path)
    return {"found": len(items), "inserted": inserted, "csv_rows": exported}
