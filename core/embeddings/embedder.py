from sentence_transformers import SentenceTransformer
import numpy as np
from configs.settings import EMBEDDING_MODEL

model = SentenceTransformer(EMBEDDING_MODEL)

import numpy as np

class Embedder:
    def __init__(self, dim: int = 128):
        self.dim = dim

    def embed(self, text: str):
        # deterministic fake embedding (better than random)
        return np.ones(self.dim).tolist()
class RealEmbedder:
    def __init__(self):
        self.model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")

    def embed(self, text):
        vec = self.model.encode(text)
        vec = np.array(vec)

    # normalize → HUGE improvement for clustering
        vec = vec / (np.linalg.norm(vec) + 1e-9)

        return vec.tolist()
