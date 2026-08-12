from nlp.cleaner import ArabicCleaner
from nlp.normalizer import ArabicNormalizer
from nlp.sentiment import SentimentEngine

from embeddings.embedder import Embedder

from storage.vector_store import VectorStore

cleaner = ArabicCleaner()
normalizer = ArabicNormalizer()
sentiment_engine = SentimentEngine()
embedder = Embedder()
vector_store = VectorStore()

class NLPPipeline:

    def process(self, signal):

        text = signal["text"]

        text = cleaner.clean(text)

        text = normalizer.normalize(text)

        sentiment = sentiment_engine.analyze(text)

        embedding = embedder.embed(text)

        embedding_id = vector_store.save_embedding(
            embedding,
            payload={
                "country": signal["country"],
                "source": signal["source"]
            }
        )

        signal["text"] = text

        signal["sentiment"] = sentiment

        signal["embedding_id"] = embedding_id

        return signal
