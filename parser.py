from bs4 import BeautifulSoup
from urllib.parse import urljoin
from datetime import datetime, timezone

def parse_items(html: str, base_url: str, item_selector: str = ".quote",
                title_selector: str = ".text", link_selector: str = "a",
                text_selector: str = ".text") -> list[dict]:
    """Parse page HTML using configurable CSS selectors."""
    soup = BeautifulSoup(html, "html.parser")
    results = []
    for item in soup.select(item_selector):
        title_node = item.select_one(title_selector)
        link_node = item.select_one(link_selector)
        text_node = item.select_one(text_selector)
        title = title_node.get_text(" ", strip=True) if title_node else ""
        text = text_node.get_text(" ", strip=True) if text_node else title
        href = link_node.get("href", "") if link_node else ""
        link = urljoin(base_url, href) if href else base_url
        if not title and not text:
            continue
        results.append({
            "title": title or text[:120],
            "url": link,
            "content": text,
            "source_url": base_url,
            "scraped_at": datetime.now(timezone.utc).isoformat(),
        })
    return results
