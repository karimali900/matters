
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.cluster import DBSCAN
from sklearn.metrics.pairwise import cosine_similarity

# =====================================================
# 🧠 LOAD MODEL (MULTILINGUAL)
# =====================================================

model = SentenceTransformer(
    "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)

# =====================================================
# 🔵 SEMANTIC ENGINE CLASS
# =====================================================

class SemanticEngine:

    def analyze(self, text):

        score = 0

        if "flood" in text:
            score += 0.8

        if "price" in text:
            score += 0.6

        if "wheat" in text:
            score += 0.7

        return {
            "topic": "agriculture",
            "risk_score": score
        }

    # ---------------------------------------------
    # 1. EMBEDDING GENERATION
    # ---------------------------------------------
    def embed(self, texts):
        return model.encode(texts)

    # ---------------------------------------------
    # 2. CLUSTER DETECTION
    # ---------------------------------------------
    def cluster(self, texts):

        embeddings = self.embed(texts)

        clustering = DBSCAN(
            eps=1 - self.threshold,
            min_samples=2,
            metric="cosine"
        )

        labels = clustering.fit_predict(embeddings)

        clusters = {}

        for idx, label in enumerate(labels):

            if label == -1:
                continue

            clusters.setdefault(label, []).append(texts[idx])

        return clusters

    # ---------------------------------------------
    # 3. TREND SCORE (IMPORTANCE)
    # ---------------------------------------------
    def trend_strength(self, cluster):

        embeddings = self.embed(cluster)

        centroid = np.mean(embeddings, axis=0)

        similarity = cosine_similarity([centroid], embeddings)[0]

        return float(np.mean(similarity) * 100)

    # ---------------------------------------------
    # 4. FULL ANALYSIS PIPELINE
    # ---------------------------------------------
    def analyze(self, texts):

        clusters = self.cluster(texts)

        results = []

        for cid, cluster in clusters.items():

            strength = self.trend_strength(cluster)

            results.append({
                "cluster_id": cid,
                "size": len(cluster),
                "strength": round(strength, 2),
                "texts": cluster
            })

        # sort by strength (most important trends first)
        results.sort(key=lambda x: x["strength"], reverse=True)

        return results
