from core.ingestion.rss_ingestor import fetch_rss
from core.ingestion.telegram_ingestor import fetch_telegram


def collect_events():
    events = []

    events.extend(fetch_rss())
    events.extend(fetch_telegram())

    return events
