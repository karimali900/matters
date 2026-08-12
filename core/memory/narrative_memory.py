from collections import defaultdict
from datetime import datetime


class NarrativeMemory:

    def __init__(self):
        self.narratives = []

    def update(self, trend_data, signal):
        """
        Stores only meaningful trend-level narratives
        """

        entry = {
            "text": signal.text,
            "sentiment": getattr(signal, "sentiment", None),
            "dialect": getattr(signal, "dialect", None),
            "cluster": getattr(signal, "cluster", None),
            "trend": trend_data,
            "timestamp": datetime.utcnow().isoformat()
        }

        self.narratives.append(entry)

        # keep memory bounded (important for streaming systems)
        if len(self.narratives) > 200:
            self.narratives.pop(0)

    def snapshot(self):
        return {
            "total_narratives": len(self.narratives),
            "last_5": self.narratives[-5:]
        }
