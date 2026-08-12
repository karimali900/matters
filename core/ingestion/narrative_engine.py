```python
class NarrativeEngine:

    def __init__(self):

        self.rules = {

            "escalation": [
                "military",
                "missile",
                "attack",
                "border",
                "troops"
            ],

            "economic": [
                "inflation",
                "bank",
                "currency",
                "collapse",
                "market"
            ],

            "food_security": [
                "food",
                "wheat",
                "drought",
                "crop",
                "famine"
            ],

            "cyber": [
                "cyber",
                "hack",
                "breach",
                "malware"
            ]
        }

    # --------------------------------------------------
    # DETECT NARRATIVE
    # --------------------------------------------------
    def detect(self, text: str):

        text = text.lower()

        scores = {}

        for narrative, keywords in self.rules.items():

            score = 0

            for word in keywords:

                if word in text:
                    score += 1

            scores[narrative] = score

        top = max(scores, key=scores.get)

        return {
            "narrative": top,
            "score": scores[top]
        }


narrative_engine = NarrativeEngine()
```
