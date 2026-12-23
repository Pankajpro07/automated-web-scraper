from celery import Celery
from scraper.config import settings
from scraper.service import scrape_once

app = Celery("automated_web_scraper", broker=settings.redis_url)
app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    beat_schedule={
        "scrape-target-periodically": {
            "task": "scraper.tasks.scheduled_scrape",
            "schedule": settings.scrape_interval_minutes * 60.0,
        }
    },
)

@app.task(name="scraper.tasks.scheduled_scrape")
def scheduled_scrape():
    return scrape_once()
