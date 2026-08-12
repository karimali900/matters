class TopicLabeler:

    def __init__(self):

        self.labels = {
            "fuel": [
                "fuel",
                "gasoline",
                "petrol",
                "diesel",
                "oil"
            ],

            "food_inflation": [
                "bread",
                "wheat",
                "inflation",
                "food",
                "prices"
            ],

            "climate_risk": [
                "flood",
                "storm",
                "rain",
                "delta",
                "weather"
            ]
        }

    def label(self, texts):

        joined = " ".join(texts).lower()

        scores = {}

        for label, keywords in self.labels.items():

            score = sum(
                1 for word in keywords
                if word in joined
            )

            scores[label] = score

        best = max(scores, key=scores.get)

        if scores[best] == 0:
            return "unknown"

        return best
