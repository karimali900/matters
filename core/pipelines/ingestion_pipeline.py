from ingestion.rss_collector import RSSCollector

from pipelines.nlp_pipeline import NLPPipeline

from storage.postgres import PostgresStore

collector = RSSCollector()

nlp_pipeline = NLPPipeline()

postgres_store = PostgresStore()

class IngestionPipeline:

    def run(self):

        signals = collector.collect()

        processed = []

        for signal in signals:

            enriched = nlp_pipeline.process(signal)

            postgres_store.save_signal(enriched)

            processed.append(enriched)

        return processed
