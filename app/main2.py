import asyncio
from stream1 import StreamCollector
from stream2 import IntelligenceProcessor
from stream3 import LiveMemory
import sys
import os
from processor import IntelligenceProcessor
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
collector = StreamCollector()
processor = IntelligenceProcessor()
memory = LiveMemory()

async def run_stream():

    async for event in collector.stream():

        embedding = processor.embed(event["text"])

        item = {
            **event,
            "embedding": embedding
        }

        memory.add(item)

        print("🔥 LIVE:", event["text"])
        print("📡 platform:", event["platform"])
        print("-----")

asyncio.run(run_stream())
