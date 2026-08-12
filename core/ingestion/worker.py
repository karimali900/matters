import time
import threading

from core.ingestion.news_router import collect_events


def ingestion_loop():
    """
    Main background intelligence pipeline.
    Runs independently of FastAPI.
    """

    print("🧠 Ingestion Worker Started")

    while True:
        try:
            events = collect_events()

            print(f"📊 Collected events: {len(events)}")

            # 👉 HERE later you plug:
            # - trend engine
            # - risk engine
            # - AI summarizer

        except Exception as e:
            print("❌ Worker error:", e)

        time.sleep(60)  # adjust interval


def start_background_worker():
    """
    Starts ingestion in daemon thread.
    """
    thread = threading.Thread(
        target=ingestion_loop,
        daemon=True
    )
    thread.start()
