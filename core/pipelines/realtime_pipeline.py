from core.nlp.cleaner import Cleaner
from core.embeddings.embedder import Embedder
from core.intelligence.semantic_engine import SemanticEngine
from core.memory.live_memory import LiveMemory


class RealtimePipeline:

    def __init__(self):
        self.cleaner = Cleaner()
        self.embedder = Embedder()
        self.semantic = SemanticEngine()
        self.memory = LiveMemory()

    def run(self, event):

        # 1. NLP CLEANING
        text = self.cleaner.clean(event["text"])

        # 2. SEMANTIC ANALYSIS
        category = self.semantic.analyze(text)

        # 3. EMBEDDING
        vector = self.embedder.embed(text)

        # 4. BUILD SIGNAL
        signal = {
            "raw": event["text"],
            "clean": text,
            "category": category,
            "vector": vector
        }

        # 5. STORE IN MEMORY
        self.memory.add(signal)

        return signal
