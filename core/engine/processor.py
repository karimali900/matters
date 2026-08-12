from core.pipelines.realtime_pipeline import RealtimePipeline


# --------------------------------------------------
# LANGUAGE DETECTION
# --------------------------------------------------
def detect_language(text: str) -> str:
    """
    Detect Arabic vs English text.
    """

    arabic_chars = sum(
        1 for c in text
        if '\u0600' <= c <= '\u06FF'
    )

    return "ar" if arabic_chars > 3 else "en"


# --------------------------------------------------
# PROCESSOR ENGINE
# --------------------------------------------------
class Processor:

    def __init__(
        self,
        embedder,
        cleaner=None,
        sentiment=None,
        clustering=None,
        arabic=None
    ):

        self.embedder = embedder
        self.cleaner = cleaner
        self.sentiment = sentiment
        self.clustering = clustering
        self.arabic = arabic

    # --------------------------------------------------
    # MAIN PROCESSING PIPELINE
    # --------------------------------------------------
    def process(self, signal):

        # Safe extraction
        text = getattr(signal, "text", "")

        if not text:
            return signal

        # ----------------------------------------------
        # CLEANING
        # ----------------------------------------------
        if self.cleaner:
            text = self.cleaner.clean(text)

        # ----------------------------------------------
        # LANGUAGE DETECTION
        # ----------------------------------------------
        language = detect_language(text)

        # ----------------------------------------------
        # ARABIC NORMALIZATION
        # ----------------------------------------------
        dialect = "msa"

        if language == "ar" and self.arabic:

            try:
                dialect = self.arabic.detect_dialect(text)
                text = self.arabic.normalize(text)

            except Exception as e:
                print(f"Arabic normalization error: {e}")

        # ----------------------------------------------
        # EMBEDDING
        # ----------------------------------------------
        embedding = None

        try:
            embedding = self.embedder.embed(text)

        except Exception as e:
            print(f"Embedding error: {e}")

        # ----------------------------------------------
        # SENTIMENT
        # ----------------------------------------------
        sentiment = None

        if self.sentiment:

            try:
                sentiment = self.sentiment.analyze(text)

            except Exception as e:
                print(f"Sentiment error: {e}")

        # ----------------------------------------------
        # CLUSTERING
        # ----------------------------------------------
        cluster = 0

        if self.clustering and embedding is not None:

            try:
                cluster = self.clustering.assign(embedding)

            except Exception as e:
                print(f"Clustering error: {e}")

        # ----------------------------------------------
        # UPDATE SIGNAL OBJECT
        # ----------------------------------------------
        signal.text = text
        signal.language = language
        signal.embedding = embedding
        signal.sentiment = sentiment
        signal.cluster = cluster
        signal.dialect = dialect

        return signal


# --------------------------------------------------
# STANDARD ENTRY POINT
# --------------------------------------------------
def process_signal(signal):
    """
    Entry point expected by scheduler.
    """

    try:

        pipeline = RealtimePipeline()

        return pipeline.process(signal)

    except Exception as e:

        print(f"Pipeline error: {e}")

        # Safe fallback object
        return {
            "text": getattr(signal, "text", ""),
            "language": "unknown",
            "cluster": 0,
            "topic": "unknown",
            "trend": {
                "score": 0
            },
            "risk": {
                "level": "LOW"
            },
            "prediction": {}
        }
