import csv
import sqlite3
from pathlib import Path

SCHEMA = '''
CREATE TABLE IF NOT EXISTS scraped_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    url TEXT NOT NULL UNIQUE,
    content TEXT,
    source_url TEXT NOT NULL,
    scraped_at TEXT NOT NULL
);
'''

def connect(db_path: str) -> sqlite3.Connection:
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(db_path)
    connection.execute(SCHEMA)
    connection.commit()
    return connection

def save_items(db_path: str, items: list[dict]) -> int:
    """Insert new items; URL uniqueness prevents duplicate rows."""
    with connect(db_path) as conn:
        before = conn.total_changes
        conn.executemany(
            '''INSERT OR IGNORE INTO scraped_items
               (title, url, content, source_url, scraped_at)
               VALUES (:title, :url, :content, :source_url, :scraped_at)''',
            items
        )
        return conn.total_changes - before

def fetch_items(db_path: str) -> list[tuple]:
    with connect(db_path) as conn:
        return conn.execute(
            "SELECT id, title, url, content, source_url, scraped_at "
            "FROM scraped_items ORDER BY id"
        ).fetchall()

def export_csv(db_path: str, csv_path: str) -> int:
    rows = fetch_items(db_path)
    Path(csv_path).parent.mkdir(parents=True, exist_ok=True)
    with open(csv_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["id", "title", "url", "content", "source_url", "scraped_at"])
        writer.writerows(rows)
    return len(rows)
