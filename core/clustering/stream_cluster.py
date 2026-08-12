import numpy as np


class StreamClusterer:

    def __init__(self, similarity_threshold=0.58):

        self.similarity_threshold = similarity_threshold

        self.clusters = {}
        self.next_cluster_id = 0

    # -------------------------
    # cosine similarity
    # -------------------------
    def similarity(self, a, b):

        a = np.array(a)
        b = np.array(b)

        return np.dot(a, b) / (
            np.linalg.norm(a) *
            np.linalg.norm(b) + 1e-9
        )

    # -------------------------
    # assign cluster
    # -------------------------
    def assign(self, embedding):

        # first cluster ever
        if not self.clusters:

            cluster_id = self.next_cluster_id

            self.clusters[cluster_id] = {
                "centroid": embedding,
                "count": 1
            }

            self.next_cluster_id += 1

            return cluster_id

        best_cluster = None
        best_similarity = 0

        # compare against existing centroids
        for cluster_id, cluster_data in self.clusters.items():

            sim = self.similarity(
                embedding,
                cluster_data["centroid"]
            )

            if sim > best_similarity:
                best_similarity = sim
                best_cluster = cluster_id

        # attach to existing cluster
        if best_similarity >= self.similarity_threshold:

            cluster = self.clusters[best_cluster]

            count = cluster["count"]

            old_centroid = np.array(cluster["centroid"])

            new_centroid = (
                (old_centroid * count) + embedding
            ) / (count + 1)

            cluster["centroid"] = new_centroid.tolist()
            cluster["count"] += 1

            return best_cluster

        # create new cluster
        cluster_id = self.next_cluster_id

        self.clusters[cluster_id] = {
            "centroid": embedding,
            "count": 1
        }

        self.next_cluster_id += 1

        return cluster_id
