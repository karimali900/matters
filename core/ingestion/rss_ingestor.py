import feedparser
from datetime import datetime, timezone
from typing import List, Dict, Set
import hashlib

from core.bus.event_bus import publish_event
# --------------------------------------------------
# RSS SOURCES
# --------------------------------------------------
RSS_FEEDS = {
    "Egypt": "https://news.google.com/rss?hl=en-EG&gl=EG&ceid=EG:en",
    "Saudi Arabia": "https://news.google.com/rss?hl=en-SA&gl=SA&ceid=SA:en",
    "CNN": "https://rss.cnn.com/rss/edition_world.rss",
    "BBC": "https://feeds.bbci.co.uk/news/world/rss.xml",
    "Al Jazeera": "https://www.aljazeera.com/xml/rss/all.xml",

    "Al Jazeera Arabic": "https://www.aljazeera.net/aljazeerarss/ar",
    "Sky News Arabia": "https://www.skynewsarabia.com/web/rss",
    "RT Arabic": "https://arabic.rt.com/rss/",
    "Youm7": "https://www.youm7.com/rss/SectionRss?SectionID=65",
    "BBC Arabic": "https://feeds.bbci.co.uk/arabic/rss.xml",
}

def collect(self):

    signals = []

    for source, url in RSS_FEEDS.items():

        # parsing logic...

        signals.append(signal)

    # publish AFTER collection
    for signal in signals:
        publish_event(signal)

    return signals
# --------------------------------------------------
# LANGUAGE DETECTOR
# --------------------------------------------------
def detect_language(text: str) -> str:
    arabic_chars = sum(1 for c in text if '\u0600' <= c <= '\u06FF')
    return "ar" if arabic_chars > 3 else "en"


# --------------------------------------------------
# SIMPLE TOPIC HEURISTIC (for your AI engine)
# --------------------------------------------------
def detect_topic(text: str) -> str:
    text_lower = text.lower()

    if any(w in text_lower for w in ["war", "attack", "missile", "strike", "conflict"]):
        return "security"

    if any(w in text_lower for w in ["economy", "inflation", "market", "oil", "price"]):
        return "economy"

    if any(w in text_lower for w in ["weather", "storm", "flood", "heat"]):
        return "weather"

    if any(w in text_lower for w in ["technology", "ai", "software", "cyber"]):
        return "technology"

    return "general"


# --------------------------------------------------
# SIGNAL BUILDER
# --------------------------------------------------
def build_signal(title: str, source: str, url: str) -> Dict:
    text = title.strip()

    return {
        "id": hashlib.md5(text.encode()).hexdigest(),
        "text": text,
        "source": source,
        "url": url,
        "language": detect_language(text),
        "topic": detect_topic(text),
        "severity": "high" if detect_topic(text) == "security" else "normal",
        "created_at": datetime.now(timezone.utc).isoformat()
    }


# --------------------------------------------------
# RSS COLLECTOR
# --------------------------------------------------
class RSSCollector:

    def __init__(self):
        self.max_entries = 5
        self.seen_ids: Set[str] = set()

    def collect(self) -> List[Dict]:

        signals = []

        for source, url in RSS_FEEDS.items():

            try:
                print(f"📡 Fetching RSS: {source}")

                feed = feedparser.parse(url)

                if feed.bozo:
                    print(f"⚠ Warning: malformed feed -> {source}")

                entries = feed.entries[:self.max_entries]

                for entry in entries:

                    title = getattr(entry, "title", "").strip()
                    link = getattr(entry, "link", "").strip()

                    if not title:
                        continue

                    signal = build_signal(title, source, link)

                    # global dedup across runs
                    if signal["id"] in self.seen_ids:
                        continue

                    self.seen_ids.add(signal["id"])
                    signals.append(signal)

            except Exception as e:
                print(f"❌ RSS ERROR [{source}] -> {e}")
                continue

        print(f"✅ RSS collected: {len(signals)} items")
        return signals


# --------------------------------------------------
# PUBLIC FUNCTION
# --------------------------------------------------
def fetch_rss() -> List[Dict]:
    return RSSCollector().collect()


# --------------------------------------------------
# COMPATIBILITY LOOP (FIXES YOUR IMPORT ERROR)
# --------------------------------------------------
def rss_loop():
    """
    Compatibility wrapper for scheduler systems expecting loop-style ingestion.
    """
    return fetch_rss()
