import argparse
from scraper.service import scrape_once
from scraper.config import settings
from scraper.database import export_csv, fetch_items

def main():
    parser = argparse.ArgumentParser(description="Automated Web Scraper")
    parser.add_argument("command", choices=["scrape", "export", "count"])
    args = parser.parse_args()

    if args.command == "scrape":
        result = scrape_once()
        print(f"Scrape complete: found {result['found']}, inserted {result['inserted']}, "
              f"CSV rows {result['csv_rows']}")
    elif args.command == "export":
        count = export_csv(settings.database_path, settings.csv_path)
        print(f"Exported {count} rows to {settings.csv_path}")
    else:
        print(f"Stored records: {len(fetch_items(settings.database_path))}")

if __name__ == "__main__":
    main()
