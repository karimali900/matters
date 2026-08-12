import threading

from core.ingestion.workers.rss_worker import run_rss_worker
from core.intelligence.consumer import intelligence_consumer


def start_runtime():

    workers = [

        threading.Thread(
            target=run_rss_worker,
            daemon=True
        ),

        threading.Thread(
            target=intelligence_consumer,
            daemon=True
        ),
    ]

    for worker in workers:
        worker.start()

    print("🚀 Runtime Started")
