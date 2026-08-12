from core.engine.orchestrator import Orchestrator

# Core analytical engines
from core.nlp.cleaner import Cleaner
from core.embeddings.embedder import RealEmbedder
from core.clustering.stream_cluster import StreamClusterer
from core.dialects.arabic_intelligence import ArabicIntelligence
from core.nlp.sentiment import DummySentiment

def build_system():
    # 1. Initialize Analytics
    cleaner = Cleaner()
    embedder = RealEmbedder()
    clustering = StreamClusterer()
    arabic_intel = ArabicIntelligence()
    sentiment = DummySentiment()

    # 2. Initialize Real Infrastructure safely
    try:
        # 🔥 Moved imports INSIDE the try block to prevent hard crashes
        from storage.relational.postgres import PostgresDB
        from storage.vector.qdrant import QdrantStore
        from core.bus.event_bus import EventBus

        db_store = PostgresDB()
        vector_store = QdrantStore()
        event_bus = EventBus()
        print("✅ Real Infrastructure successfully linked!")

    except ImportError as e:
        print(f"⚠️ Missing or misnamed infrastructure class: {e}. Falling back to Memory-Only Mode.")
        db_store, vector_store, event_bus = None, None, None
    except Exception as e:
        print(f"⚠️ Infrastructure Connection Error: {e}. Falling back to Memory-Only Mode.")
        db_store, vector_store, event_bus = None, None, None

    # 3. Build the True Orchestrator
    return Orchestrator(
        cleaner=cleaner,
        embedder=embedder,
        sentiment=sentiment,
        clustering=clustering,
        arabic_intel=arabic_intel,
        db_store=db_store,
        vector_store=vector_store,
        event_bus=event_bus
    )
