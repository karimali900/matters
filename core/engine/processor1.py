from sentence_transformers import SentenceTransformer

from models.signals import Signal
class Processor:

    def process(self, event):

        text = event["text"]

        return {
            "text": text,
            "risk_score": 0.82,
            "topic": "agriculture"
        }

        self.model = SentenceTransformer(
            "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
        )

    def embed(self, text):

        embedding = self.model.encode(text)

        return embedding.tolist()

    def sentiment(self, text):

        negative = [
            "war",
            "crisis",
            "inflation",
            "غلاء",
            "حرب",
            "أزمة"
        ]

        text = text.lower()

        for word in negative:
            if word in text:
                return "negative"

        return "neutral"

    def risk_score(self, text):

        danger = [
            "war",
            "explosion",
            "attack",
            "حرب",
            "انفجار"
        ]

        text = text.lower()

        score = 0

        for word in danger:
            if word in text:
                score += 25

        return min(score, 100)
    def process(signal: Signal) -> Signal:
        signal.sentiment = analyze_sentiment(signal.text)
        signal.risk_score = compute_risk(signal.text)
        signal.embedding = embed(signal.text)
        return signal
