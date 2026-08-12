from core.engine.orchestrator import Orchestrator

from core.nlp.cleaner import Cleaner
from core.embeddings.embedder import RealEmbedder
from core.clustering.stream_cluster import StreamClusterer
from core.dialects.arabic_intelligence import ArabicIntelligence

from core.nlp.sentiment import DummySentiment


def build_system():

    cleaner = Cleaner()

    embedder = RealEmbedder()

    clustering = StreamClusterer()

    arabic_intel = ArabicIntelligence()

    sentiment = DummySentiment()

    return Orchestrator(
        cleaner=cleaner,
        embedder=embedder,
        sentiment=sentiment,
        clustering=clustering,
        arabic_intel=arabic_intel
    )
