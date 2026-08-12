from qdrant_client import QdrantClient


class QdrantStore:
    def __init__(self, host="localhost", port=6333):
        self.client = QdrantClient(
            host=host,
            port=port
        )

    def health(self):
        return self.client.get_collections()
