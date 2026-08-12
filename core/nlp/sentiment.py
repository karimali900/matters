class SentimentAnalyzer:

    def analyze(self, text: str, dialect: str = "msa") -> float:
        positive_words = ["good", "great", "زيادة", "تحسن", "ممتاز"]
        negative_words = ["bad", "crisis", "غالي", "نقص", "كارثة"]

        score = 0

        for w in positive_words:
            if w in text:
                score += 1

        for w in negative_words:
            if w in text:
                score -= 1

        # dialect adjustment
        if dialect == "egyptian":
            score *= 1.1
        elif dialect == "gulf":
            score *= 1.05

        return float(score)
class DummySentiment:
    def analyze(self, text, dialect=None):
        text = text.lower()

        if any(w in text for w in [
            "rise", "rising", "crisis", "shortage",
            "inflation", "storm", "risk"
        ]):
            return "negative"

        if any(w in text for w in [
            "growth", "increase", "improve", "boost"
        ]):
            return "positive"

        return "neutral"
