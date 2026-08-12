from datetime import datetime
from core.narrative.topic_labeler import TopicLabeler

class LiveMemory:

    def __init__(self):
        self.memory = {}

    def update(self, trend_data, signal, topic=None):
        # ignore noise
        if not trend_data.get("trend"):
            return

        cluster_id = trend_data["cluster"]

        if cluster_id not in self.memory:
            self.memory[cluster_id] = {
                "events": [],
                "first_seen": datetime.utcnow().isoformat(),
                "last_seen": datetime.utcnow().isoformat(),
                "event_count": 0,
                "sentiments": [],
                "dialects": set(),
                "topics": [],
                "labels": set()
            }

        cluster = self.memory[cluster_id]

        cluster["events"].append(signal.text)
        cluster["event_count"] += 1
        cluster["last_seen"] = datetime.utcnow().isoformat()

        cluster["sentiments"].append(signal.sentiment)
        cluster["dialects"].add(signal.dialect)

        if topic:
            cluster["labels"].add(topic)

        cluster["topics"].append(signal.text[:60])

    def snapshot(self):
        output = {}

        for cluster_id, data in self.memory.items():

            output[cluster_id] = {
                "event_count": data["event_count"],
                "last_seen": data["last_seen"],
                "sample_topics": data["topics"][-3:],
                "dialects": list(data["dialects"]),
                "labels": list(data.get("labels", [])),
                "sentiment_distribution": data["sentiments"][-5:]
            }

        return output
