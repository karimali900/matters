import asyncio
from core.engine.processor import process_signal
from core.ingestion.news_router import collect_events

async def intelligence_loop(processor):

    while True:

        events = collect_events()

        for item in events:

            try:

                await processor(item)

            except Exception as e:

                print("Processing Error:", e)

        await asyncio.sleep(30)
