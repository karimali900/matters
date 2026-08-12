class CorrelationEngine:

    def __init__(self):
        self.history = {
            "fuel": 0,
            "food": 0,
            "weather": 0,
            "inflation": 0
        }

    def update(self, cluster_id, topic, trend):

        signals = []

        # map topics to macro domains
        domain = self._map_topic(topic)

        if domain:
            self.history[domain] += 1

        # 🔥 RULE-BASED ECONOMIC CHAIN LOGIC

        if self.history["fuel"] >= 2:
            signals.append({
                "type": "CHAIN_EFFECT",
                "cause": "fuel",
                "effect": "food_prices",
                "message": "Fuel crisis may increase food prices"
            })

        if self.history["weather"] >= 2:
            signals.append({
                "type": "CHAIN_EFFECT",
                "cause": "weather",
                "effect": "agriculture",
                "message": "Weather disruption may affect crop supply"
            })

        if self.history["food"] >= 2:
            signals.append({
                "type": "CHAIN_EFFECT",
                "cause": "food",
                "effect": "inflation",
                "message": "Food pressure may increase inflation"
            })

        return signals

    def _map_topic(self, topic):

        topic = (topic or "").lower()

        if "fuel" in topic or "gas" in topic:
            return "fuel"

        if "food" in topic or "wheat" in topic or "bread" in topic:
            return "food"

        if "rain" in topic or "storm" in topic or "flood" in topic:
            return "weather"

        if "inflation" in topic:
            return "inflation"

        return None
