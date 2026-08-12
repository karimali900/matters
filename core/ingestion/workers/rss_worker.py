import time
from core.ingestion.rss_ingestor import fetch_rss


def run_rss_worker():

    print("📡 RSS Worker Started")

    while True:

        try:
            fetch_rss()

        except Exception as e:
            print("❌ RSS Worker Error:", e)

        time.sleep(30)
