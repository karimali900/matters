class TopicLabeler:

    def __init__(self):

        self.labels = {
            "fuel": [
                "fuel",
                "gasoline",
                "petrol",
                "diesel",
                "oil",
                "shortage"
            ],

            "weather": [
                "flood",
                "storm",
                "rain",
                "climate",
                "delta",
                "weather"
            ],

            "food": [
                "wheat",
                "bread",
                "inflation",
                "food",
                "prices",
                "scarcity"
            ],

            "security": [
                "attack",
                "war",
                "explosion",
                "military",
                "violence"
            ]
        }

    def detect(self, text):

        text = text.lower()

        scores = {}

        for label, keywords in self.labels.items():

            score = 0

            for word in keywords:
                if word in text:
                    score += 1

            scores[label] = score

        best = max(scores, key=scores.get)

        if scores[best] == 0:
            return "unknown"

        return best
