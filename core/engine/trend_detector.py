from collections import defaultdict
from datetime import datetime


class TrendDetector:

    def __init__(self):
        self.state = {}

    def update(self, signal):

        cluster_id = signal.cluster

        if cluster_id == -1:
            return {"trend": False, "reason": "noise"}

        if cluster_id not in self.state:
            self.state[cluster_id] = {
                "count": 0,
                "sentiments": [],
                "first_seen": datetime.utcnow().isoformat(),
                "last_seen": datetime.utcnow().isoformat()
            }

        c = self.state[cluster_id]

        c["count"] += 1
        c["sentiments"].append(signal.sentiment)
        c["last_seen"] = datetime.utcnow().isoformat()

        # trend scoring
        negative_ratio = c["sentiments"].count("negative") / len(c["sentiments"])

        is_trend = (
            c["count"] >= 2 and
            negative_ratio >= 0.6
        )

        return {
            "trend": is_trend,
            "cluster": cluster_id,
            "score": c["count"],
            "negative_ratio": negative_ratio,
            "events": c["count"],
            "last_update": c["last_seen"]
        }
