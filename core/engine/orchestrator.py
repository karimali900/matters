class Orchestrator:
    def __init__(self, cleaner, embedder, sentiment, clustering, arabic_intel=None, db_store=None, vector_store=None, event_bus=None):
        # 1. Analytical Engines
        self.cleaner = cleaner
        self.embedder = embedder
        self.sentiment = sentiment
        self.clustering = clustering
        self.arabic = arabic_intel

        # 2. REAL INFRASTRUCTURE (Storage & Streaming)
        self.db_store = db_store
        self.vector_store = vector_store
        self.event_bus = event_bus

    def process(self, signal):
        # 1. clean
        text = self.cleaner.clean(signal.text)

        # 2. Arabic intelligence (SAFE GUARD)
        dialect = "msa"
        if self.arabic is not None:
            dialect = self.arabic.detect_dialect(text)
            text = self.arabic.normalize(text)

        # 3. sentiment (dialect-aware)
        sentiment_val = self.sentiment.analyze(text, dialect) if self.sentiment else "neutral"

        # 4. embedding
        embedding = self.embedder.embed(text)

        # 5. clustering
        cluster = self.clustering.assign(embedding)

        # attach results
        signal.text = text
        signal.dialect = dialect
        signal.sentiment = sentiment_val
        signal.embedding = embedding
        signal.cluster = cluster

        # ==========================================
        # 🚀 PHASE 6: REAL WORLD EXECUTION
        # ==========================================

        # A. Save relational data (Postgres) for standard querying
        if self.db_store:
            try:
                self.db_store.save(signal)
            except Exception as e:
                print(f"DB Save Error: {e}")

        # B. Save vector data (Qdrant) for AI Semantic Search
        if self.vector_store and embedding is not None:
            try:
                # Assuming signal has a unique ID, otherwise generate one
                signal_id = getattr(signal, 'id', hash(text))
                self.vector_store.upsert(
                    id=signal_id,
                    vector=embedding,
                    payload={"text": text, "cluster": cluster, "sentiment": sentiment_val}
                )
            except Exception as e:
                print(f"Vector DB Error: {e}")

        # C. Broadcast to the system (Kafka/Websockets/Alert Engine)
        if self.event_bus:
            try:
                self.event_bus.publish("signal_processed", signal)
            except Exception as e:
                print(f"Event Bus Error: {e}")

        return signal
