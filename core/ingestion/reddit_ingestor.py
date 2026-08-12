# core/ingestion/reddit_ingestor.py


import asyncio

async def reddit_loop(signal_bus):

    while True:

        signal = {

            "source": "reddit",

            "text": "oil prices spike in gulf region",

            "timestamp": "now",

            "url": "",

            "author": "reddit_user"
        }

        await signal_bus.ingest(
            signal
        )

        await asyncio.sleep(5)
