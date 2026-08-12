
import asyncio
import hashlib
import time
from collections import deque

class SignalBus:

    def __init__(self):

        self.queue = asyncio.Queue()

        self.processors = []

        self.recent_hashes = deque(maxlen=5000)

        self.running = False
    async def __call__(self, signal):
        await self.push(signal) # or whatever your broadcast method is called
    # --------------------------------------------------
    # REGISTER PROCESSOR
    # --------------------------------------------------
    def register(self, processor):

        self.processors.append(processor)

    # --------------------------------------------------
    # DEDUPLICATION
    # --------------------------------------------------
    def generate_hash(self, text: str):

        return hashlib.md5(
            text.lower().encode()
        ).hexdigest()

    def is_duplicate(self, signal):

        text = signal.get("text", "")

        signal_hash = self.generate_hash(text)

        if signal_hash in self.recent_hashes:
            return True

        self.recent_hashes.append(signal_hash)

        return False

    # --------------------------------------------------
    # INGEST SIGNAL
    # --------------------------------------------------
    async def ingest(self, signal: dict):

        if not signal.get("text"):
            return

        if self.is_duplicate(signal):
            return

        signal["ingested_at"] = time.time()

        await self.queue.put(signal)

    # --------------------------------------------------
    # MAIN LOOP
    # --------------------------------------------------
    async def start(self):

        self.running = True

        while self.running:

            signal = await self.queue.get()

            for processor in self.processors:

                try:
                    await processor(signal)

                except Exception as e:

                    print("PROCESSOR ERROR:", e)

    # --------------------------------------------------
    # STOP
    # --------------------------------------------------
    async def stop(self):

        self.running = False


# GLOBAL INSTANCE
signal_bus = SignalBus()

