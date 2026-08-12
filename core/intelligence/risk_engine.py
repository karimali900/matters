class RiskEngine:

    def evaluate(self, trend, topic, signal):

        if not trend.get("trend"):
            return {
                "level": "none",
                "score": 0
            }

        score = trend.get("score", 0)
        negative_ratio = trend.get("negative_ratio", 0)

        risk_score = 0

        # trend intensity
        risk_score += score

        # negative sentiment amplification
        risk_score += int(negative_ratio * 5)

        # topic criticality
        critical_topics = [
            "fuel",
            "food",
            "flood",
            "weather",
            "inflation",
            "water"
        ]

        if topic in critical_topics:
            risk_score += 3

        # final level
        if risk_score >= 10:
            level = "critical"

        elif risk_score >= 7:
            level = "high"

        elif risk_score >= 4:
            level = "medium"

        else:
            level = "low"

        return {
            "level": level,
            "score": risk_score,
            "topic": topic
        }
