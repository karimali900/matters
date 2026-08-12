
from core.bootstrap.system_factory import build_system

from core.engine.trend_detector import TrendDetector

from core.intelligence.topic_labeler import TopicLabeler
from core.intelligence.risk_engine import RiskEngine
from core.intelligence.prediction_engine import PredictionEngine
from core.intelligence.cluster_stabilizer import ClusterStabilizer

from core.intelligence.geo_engine import geo_engine
from core.intelligence.narrative_engine import narrative_engine
from core.intelligence.source_reliability import source_reliability


# --------------------------------------------------
# CORE SYSTEMS
# --------------------------------------------------
orchestrator = build_system()

trend_detector = TrendDetector()

labeler = TopicLabeler()

risk_engine = RiskEngine()

prediction_engine = PredictionEngine()

stabilizer = ClusterStabilizer()


# --------------------------------------------------
# PROCESS SIGNAL
# --------------------------------------------------
async def process_signal(signal):

    # ----------------------------------------------
    # MAIN AI PIPELINE
    # ----------------------------------------------
    wrapped_signal = type(
        "Signal",
        (),
        {
            "text": signal["text"]
        }
    )()

    result = orchestrator.process(
        wrapped_signal
    )

    # ----------------------------------------------
    # TOPIC
    # ----------------------------------------------
    topic = labeler.detect(
        result.text
    )

    # ----------------------------------------------
    # TREND
    # ----------------------------------------------
    trend = trend_detector.update(
        result
    )

    # ----------------------------------------------
    # STABILIZATION
    # ----------------------------------------------
    stable_topic = stabilizer.stabilize(
        result.cluster,
        result.embedding,
        topic
    )

    # ----------------------------------------------
    # RISK
    # ----------------------------------------------
    risk = risk_engine.evaluate(
        trend,
        stable_topic,
        result
    )

    # ----------------------------------------------
    # PREDICTION
    # ----------------------------------------------
    prediction = prediction_engine.update(
        result.cluster,
        trend,
        risk
    )

    # ----------------------------------------------
    # GEO
    # ----------------------------------------------
    geo = geo_engine.detect(
        result.text
    )

    # ----------------------------------------------
    # NARRATIVE
    # ----------------------------------------------
    narrative = narrative_engine.detect(
        result.text
    )

    # ----------------------------------------------
    # RELIABILITY
    # ----------------------------------------------
    reliability = source_reliability.evaluate(
        signal.get("source", "unknown")
    )

    # ----------------------------------------------
    # FINAL PAYLOAD
    # ----------------------------------------------
    payload = {

        "text": result.text,

        "cluster": result.cluster,

        "topic": stable_topic,

        "trend": trend,

        "risk": risk,

        "prediction": prediction,

        "geo": geo,

        "narrative": narrative,

        "reliability": reliability,

        "source": signal.get("source")
    }

    return payload

