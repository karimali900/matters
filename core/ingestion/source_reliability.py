```python
class SourceReliability:

    def __init__(self):

        self.source_scores = {

            "reuters": 0.95,
            "ap": 0.93,
            "bbc": 0.90,
            "reddit": 0.55,
            "telegram": 0.45,
            "x": 0.50,
            "tiktok": 0.35
        }

    # --------------------------------------------------
    # SCORE SOURCE
    # --------------------------------------------------
    def evaluate(self, source: str):

        source = source.lower()

        return self.source_scores.get(
            source,
            0.40
        )


source_reliability = SourceReliability()
```
