from collections import Counter

class ClusterInterpreter:

    def __init__(self):
        pass

    def label(self, cluster_data):
        """
        Converts raw cluster events into human meaning.
        """

        events = cluster_data.get("events", [])
        if not events:
            return "unknown_cluster"

        text = " ".join(events).lower()

        labels = []

        # simple semantic tagging (upgrade later with LLM)
        if any(w in text for w in ["fuel", "gas", "petrol", "shortage"]):
            labels.append("energy_supply_issue")

        if any(w in text for w in ["flood", "rain", "storm", "weather"]):
            labels.append("weather_disruption")

        if any(w in text for w in ["price", "inflation", "wheat", "bread", "food"]):
            labels.append("economic_pressure")

        if not labels:
            labels.append("general_activity")

        return "_".join(labels)
