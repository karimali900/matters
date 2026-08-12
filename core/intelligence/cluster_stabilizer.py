class ClusterStabilizer:

    def __init__(self):
        self.history = {}

    def stabilize(self, cluster_id, embedding, topic):

        if cluster_id not in self.history:
            self.history[cluster_id] = {
                "count": 0,
                "topics": {},
                "stable_label": None
            }

        data = self.history[cluster_id]
        data["count"] += 1

        data["topics"][topic] = data["topics"].get(topic, 0) + 1

        # choose dominant topic
        stable = max(data["topics"], key=data["topics"].get)

        data["stable_label"] = stable

        return stable
