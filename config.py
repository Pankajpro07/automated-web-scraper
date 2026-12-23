from dataclasses import dataclass
import os
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Settings:
    url: str = os.getenv("SCRAPER_URL", "https://quotes.toscrape.com/")
    mode: str = os.getenv("SCRAPER_MODE", "beautifulsoup").lower()
    item_selector: str = os.getenv("ITEM_SELECTOR", ".quote")
    title_selector: str = os.getenv("TITLE_SELECTOR", ".text")
    link_selector: str = os.getenv("LINK_SELECTOR", "a")
    text_selector: str = os.getenv("TEXT_SELECTOR", ".text")
    wait_seconds: int = int(os.getenv("WAIT_SECONDS", "3"))
    database_path: str = os.getenv("DATABASE_PATH", "data/scraper.db")
    csv_path: str = os.getenv("CSV_PATH", "exports/scraped_data.csv")
    redis_url: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    scrape_interval_minutes: int = int(os.getenv("SCRAPE_INTERVAL_MINUTES", "30"))

settings = Settings()
