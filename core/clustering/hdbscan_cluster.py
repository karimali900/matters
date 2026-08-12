import numpy as np
import hdbscan


class HDBSCANClusterer:

    def __init__(self):
        self.embeddings = []
        self.model = hdbscan.HDBSCAN(
            min_cluster_size=2,
            min_samples=1,
            metric="euclidean"
        )

        self.labels_ = None

    def assign(self, embedding):

        self.embeddings.append(embedding)

        # not enough data → no cluster yet
        if len(self.embeddings) < 3:
            return -1

        X = np.array(self.embeddings)

        # IMPORTANT: do NOT scale embeddings with StandardScaler

        self.labels_ = self.model.fit_predict(X)

        return int(self.labels_[-1])
