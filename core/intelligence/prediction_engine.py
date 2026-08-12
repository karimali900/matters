class PredictionEngine:

    def __init__(self):
        self.history = {}

    def update(self, cluster_id, trend, risk):

        if cluster_id not in self.history:
            self.history[cluster_id] = {
                "trend_count": 0,
                "risk_score": 0,
                "events": 0
            }

        h = self.history[cluster_id]

        h["events"] += 1

        if trend.get("trend"):
            h["trend_count"] += 1

        if isinstance(risk, dict):
            h["risk_score"] += risk.get("score", 0)

        return self.predict(cluster_id)

    def predict(self, cluster_id):

        h = self.history[cluster_id]

        # simple risk logic (first version)
        score = (
            h["trend_count"] * 2 +
            h["risk_score"]
        )

        if score >= 10:
            return {
                "cluster": cluster_id,
                "prediction": "HIGH_ESCALATION",
                "confidence": 0.85
            }

        if score >= 5:
            return {
                "cluster": cluster_id,
                "prediction": "MODERATE_ESCALATION",
                "confidence": 0.6
            }

        return {
            "cluster": cluster_id,
            "prediction": "STABLE",
            "confidence": 0.4
        }
