class NarrativeEngine:

    def build_story(self, memory_snapshot):

        stories = []

        for cluster_id, data in memory_snapshot.items():

            label = data.get("label", "unknown")
            count = data.get("event_count", 0)
            sentiments = data.get("sentiment_distribution", [])

            negative = sentiments.count("negative")

            if count >= 2:

                stories.append({
                    "cluster": cluster_id,
                    "story": f"{label} is emerging with {count} events",
                    "risk": "high" if negative >= 2 else "medium",
                    "confidence": count
                })

        return stories
