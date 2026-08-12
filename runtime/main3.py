import asyncio
from core.streaming.stream_manager import StreamManager
from core.engine.processor import Processor
from core.engine.orchestrator import Orchestrator
from core.embeddings.embedder import Embedder
from core.streaming.stream_manager import StreamManager

stream = StreamManager()
processor = IntelligenceProcessor()
memory = LiveMemory()
stream = StreamManager()

async def run_stream():

   async for event in stream.stream():
        embedding = processor.embed(event["text"])

        item = {
            **event,
            "embedding": embedding
        }

        memory.add(item)
async def main():
    stream = StreamManager()
    processor = Processor()
    orchestrator = Orchestrator()

    async for event in stream.stream():
        signal = processor.process(event)
        result = orchestrator.run(signal)
        print(result)

        print("🔥 LIVE:", event["text"])
        print("📡 platform:", event["platform"])
        print("-----")

asyncio.run(run_stream())
