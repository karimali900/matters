class AlertEngine:

    def __init__(self):
        self.triggered = []

    def evaluate(self, trend, risk, topic):

        alerts = []

        # 1. Trend alert
        if trend.get("trend") is True:
            alerts.append({
                "type": "TREND_SPIKE",
                "topic": topic,
                "cluster": trend.get("cluster"),
                "score": trend.get("score"),
                "message": f"🔥 Trend spike detected: {topic}"
            })

        # 2. Risk alert
        if risk and risk.get("level") in ["high", "critical"]:
            alerts.append({
                "type": "RISK_ALERT",
                "topic": topic,
                "level": risk.get("level"),
                "message": f"⚠️ High risk detected: {topic}"
            })

        # store history
        self.triggered.extend(alerts)

        return alerts
