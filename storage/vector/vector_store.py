import uuid

from vector.qdrant_client import client

COLLECTION_NAME = "signals"

class VectorStore:

    def save_embedding(self, embedding, payload):

        point_id = str(uuid.uuid4())

        client.upsert(
            collection_name=COLLECTION_NAME,
            points=[
                {
                    "id": point_id,
                    "vector": embedding,
                    "payload": payload
                }
            ]
        )

        return point_id
