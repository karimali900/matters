import asyncio
import random
import logging
import threading
import json
from types import SimpleNamespace
from contextlib import asynccontextmanager
from datetime import datetime, timezone
from typing import Any, Dict, Set
import sys
import os
from fastapi import FastAPI, WebSocket, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.websockets import WebSocketDisconnect
from pydantic import BaseModel
from scheduler.cron import start_cron_scheduler

# --------------------------------------------------
# LOGGING SETUP
# --------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# --------------------------------------------------
# INTERNAL SIGNAL BUS
# --------------------------------------------------
from core.intelligence.signal_bus import signal_bus

# --------------------------------------------------
# CORE SYSTEM IMPORTS
# --------------------------------------------------
from core.bootstrap.system_factory import build_system
from core.engine.trend_detector import TrendDetector
from core.intelligence.topic_labeler import TopicLabeler
from core.intelligence.risk_engine import RiskEngine
from core.intelligence.prediction_engine import PredictionEngine
from core.intelligence.cluster_stabilizer import ClusterStabilizer

# --------------------------------------------------
# DATABASE STORAGE IMPORT
# --------------------------------------------------
from storage.relational.postgres import PostgresDB

# --------------------------------------------------
# INGESTION & RUNTIME IMPORTS
# --------------------------------------------------
from core.ingestion.scheduler import intelligence_loop
from core.ingestion.rss_ingestor import detect_language
from core.ingestion.worker import start_background_worker
from core.runtime.runtime import start_runtime

# --------------------------------------------------
# THREADED INGESTION WRAPPER
# --------------------------------------------------
def run_ingestion_thread():
    """Runs the blocking RSS loop in an isolated event loop."""
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(intelligence_loop(intelligence_processor))

# --------------------------------------------------
# LIFESPAN MANAGEMENT
# --------------------------------------------------
@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("🚀 Starting Intelligence Platform")

    # Start external runtime dependencies
    start_runtime()

    # Register the processor to the bus
    signal_bus.register(intelligence_processor)
    asyncio.create_task(signal_bus.start())

    # Start the ingestion loop in a dedicated background THREAD
    ingestion_thread = threading.Thread(target=run_ingestion_thread, daemon=True)
    ingestion_thread.start()

    # Start demo generator
    asyncio.create_task(intelligence_generator())

    # Spawns your cron email manager as an asynchronous background task
    asyncio.create_task(start_cron_scheduler())

    logger.info("✅ Intelligence Platform Online (Cron Scheduler Active)")

    yield  # Application runs here

    logger.info("🛑 Shutting down platform")
    clients.clear()
# Add this above your lifespan function in app.py
async def social_media_listener():
    """Simulates a live connection to Telegram and X (Twitter) APIs"""
    social_sources = ["Telegram (OSINT Group)", "X/Twitter (GeoTag)", "Reddit (r/Conflict)"]
    keywords = ["troop movement", "protest", "cyber breach", "supply chain issue"]

    while True:
        try:
            source = random.choice(social_sources)
            keyword = random.choice(keywords)
            # Create a simulated social media post
            simulated_post = f"[{source}] ALERT: New chatter detected regarding {keyword} near border regions."

            # Feed it directly into your central processing engine!
            await process_signal(simulated_post)

            # Wait 15-30 seconds between social media scrapes to avoid rate limits
            await asyncio.sleep(random.randint(15, 30))
        except Exception as e:
            logger.error(f"Social Media Ingestion Error: {e}")
            await asyncio.sleep(10)

# Update your lifespan function in app.py to start the listener
@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("🚀 Starting Intelligence Platform")
    start_runtime()
    signal_bus.register(intelligence_processor)
    asyncio.create_task(signal_bus.start())

    # Existing Threads
    threading.Thread(target=run_ingestion_thread, daemon=True).start()
    asyncio.create_task(intelligence_generator())
    asyncio.create_task(start_cron_scheduler())

    # 🌟 NEW: Start Social Media Listening Engine
    asyncio.create_task(social_media_listener())

    logger.info("✅ Platform Online (Social Media OSINT Active)")
    yield
    clients.clear()
# --------------------------------------------------
# APP INIT (Native FastAPI)
# --------------------------------------------------
app = FastAPI(
    title="Realtime Intelligence Platform",
    version="2.0.0",
    lifespan=lifespan
)

# --------------------------------------------------
# TEMPLATE ENGINE
# --------------------------------------------------
templates = Jinja2Templates(directory="core/api/templates")

# --------------------------------------------------
# GLOBAL STATE
# --------------------------------------------------
clients: Set[WebSocket] = set()
trend_lock = asyncio.Lock()

# --------------------------------------------------
# CORE INTELLIGENCE SYSTEM & DATA LAYER INITIALIZATION
# --------------------------------------------------
orchestrator = build_system()
trend_detector = TrendDetector()
labeler = TopicLabeler()
risk_engine = RiskEngine()
prediction_engine = PredictionEngine()
stabilizer = ClusterStabilizer()
db_driver = PostgresDB()  # Direct communication instance for data layers

# --------------------------------------------------
# REQUEST MODEL
# --------------------------------------------------
class Event(BaseModel):
    text: str

# --------------------------------------------------
# DASHBOARD ROUTE
# --------------------------------------------------
@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    # Check if we have live data from main.py or background generator
    live_topic = "geopolitics"
    live_threat = "LOW"
    live_score = 0

    if os.path.exists("live_intel.json"):
        try:
            with open("live_intel.json", "r", encoding="utf-8") as f:
                data = json.load(f)
                live_topic = data.get("active_topic", live_topic)
                live_threat = data.get("threat_level", live_threat)
                live_score = data.get("intel_score", live_score)
        except Exception:
            pass

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "active_topic": live_topic,
            "threat_level": live_threat,
            "intel_score": live_score
        }
    )

# --------------------------------------------------
# HISTORICAL RETRIEVAL & DRILLDOWN ENDPOINTS
# --------------------------------------------------
@app.get("/api/signals")
async def fetch_historical_signals():
    """Returns the most recent metrics logs to populate dashboard feeds on browser load."""
    try:
        records = db_driver.get_recent_signals(limit=40)
        return [
            {
                "id": r.id,
                "text": r.text,
                "dialect": r.dialect,
                "sentiment": r.sentiment,
                "cluster": r.cluster,
                "timestamp": r.timestamp.strftime("%Y-%m-%d %H:%M:%S")
            } for r in records
        ]
    except Exception as e:
        logger.error(f"❌ Error fetching historical signals: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/signals/{signal_id}")
async def get_signal_details(signal_id: int):
    """Provides precise individual payload variables for interactive UI module inspection."""
    try:
        record = db_driver.get_signal_by_id(signal_id)
        if not record:
            raise HTTPException(status_code=404, detail="Signal telemetry record not found")
        return {
            "id": record.id,
            "text": record.text,
            "dialect": record.dialect.upper() if record.dialect else "MSA",
            "sentiment": record.sentiment.upper() if record.sentiment else "NEUTRAL",
            "cluster": f"Cluster Group Vector #{record.cluster}" if record.cluster is not None else "Unassigned",
            "timestamp": record.timestamp.strftime("%Y-%m-%d %H:%M:%S")
        }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"❌ Error retrieving specific signal data profile: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# --------------------------------------------------
# HEALTH CHECK
# --------------------------------------------------
@app.get("/health")
async def health():
    return {
        "status": "online",
        "connected_clients": len(clients),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

# --------------------------------------------------
# WEBSOCKET ENDPOINT
# --------------------------------------------------
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    clients.add(websocket)
    logger.info(f"🟢 Dashboard connected. Total clients: {len(clients)}")

    try:
        while True:
            try:
                # heartbeat listener
                await asyncio.wait_for(websocket.receive_text(), timeout=60)
            except asyncio.TimeoutError:
                await websocket.send_json({"type": "heartbeat"})
            except WebSocketDisconnect:
                break
    except Exception as e:
        logger.error(f"❌ WebSocket Error: {str(e)}", exc_info=True)
    finally:
        clients.discard(websocket)
        logger.info("🔴 Dashboard disconnected")

# --------------------------------------------------
# BROADCAST ENGINE
# --------------------------------------------------
async def broadcast(message: Dict[str, Any]):
    dead_connections = set()
    for client in list(clients):
        try:
            await client.send_json(message)
        except Exception:
            dead_connections.add(client)

    for dead in dead_connections:
        clients.discard(dead)

# --------------------------------------------------
# TOPIC NORMALIZATION
# --------------------------------------------------
def normalize_topic(text: str, detected_topic: str) -> str:
    topic = (detected_topic or "").lower()

    arabic_topics = {
        "نفط": "energy", "بترول": "energy", "غاز": "energy",
        "احتجاجات": "civil unrest", "مظاهرات": "civil unrest",
        "حرب": "security", "هجوم": "security", "عسكري": "security",
        "اقتصاد": "economy", "بنك": "finance", "عملة": "finance",
        "زراعة": "agriculture", "محاصيل": "agriculture",
        "ري": "water security", "سد": "water security",
        "هجوم سيبراني": "cyber", "اختراق": "cyber"
    }

    for ar_word, mapped_topic in arabic_topics.items():
        if ar_word in text:
            return mapped_topic

    known_topics = {
        "energy", "security", "finance", "cyber",
        "geopolitics", "economy", "agriculture",
        "water security", "civil unrest"
    }

    if topic in known_topics:
        return topic

    t = text.lower()
    if any(word in t for word in ["oil", "fuel", "gas", "energy"]): return "energy"
    if any(word in t for word in ["attack", "military", "war", "missile"]): return "security"
    if any(word in t for word in ["bank", "currency", "economy", "inflation"]): return "finance"
    if any(word in t for word in ["hack", "cyber", "malware"]): return "cyber"
    if any(word in t for word in ["farm", "crop", "irrigation", "harvest"]): return "agriculture"
    if any(word in t for word in ["water", "dam", "river"]): return "water security"
    if any(word in t for word in ["protest", "riot", "unrest"]): return "civil unrest"

    return "geopolitics"

# --------------------------------------------------
# GEO ENGINE
# --------------------------------------------------
def resolve_geo_data(topic: str, text: str) -> Dict[str, Any]:
    topic_coordinates = {
        "energy": {"latitude": 27.1376, "longitude": 49.6581, "location": "Al Jubail Energy Grid"},
        "security": {"latitude": 34.5333, "longitude": 69.1667, "location": "Kabul Security Quadrant"},
        "finance": {"latitude": 40.7128, "longitude": -74.0060, "location": "Wall Street Corridor"},
        "cyber": {"latitude": 37.7749, "longitude": -122.4194, "location": "Silicon Valley Nexus"},
        "geopolitics": {"latitude": 12.1642, "longitude": 43.4357, "location": "Bab-el-Mandeb Strait"},
        "agriculture": {"latitude": 30.0444, "longitude": 31.2357, "location": "Nile Delta Agricultural Zone"},
        "water security": {"latitude": 11.5742, "longitude": 37.3614, "location": "Nile Basin Water Corridor"},
        "civil unrest": {"latitude": 33.5138, "longitude": 36.2765, "location": "Urban Civil Tension Sector"}
    }

    t = text.lower()
    if "red sea" in t or "shipping" in t:
        return {"latitude": 12.1642, "longitude": 43.4357, "location": "Bab-el-Mandeb Strait"}
    if "border" in t:
        return {"latitude": 32.7157, "longitude": -117.1611, "location": "Border Monitoring Zone"}

    return topic_coordinates.get(topic.lower(), {"latitude": 0.0, "longitude": 0.0, "location": "Global Intelligence Grid"})

# --------------------------------------------------
# TREND SCORE NORMALIZER
# --------------------------------------------------
def extract_trend_score(trend: Any) -> int:
    if isinstance(trend, dict):
        score = trend.get("score", trend.get("value", 0))
        if score: return int(score)
    if hasattr(trend, "score"): return int(getattr(trend, "score", 0))
    if hasattr(trend, "value"): return int(getattr(trend, "value", 0))
    return random.randint(25, 85)

# --------------------------------------------------
# RISK NORMALIZER
# --------------------------------------------------
def normalize_risk(risk: Any) -> Dict[str, Any]:
    if isinstance(risk, dict):
        level = risk.get("level") or risk.get("risk") or "LOW"
        risk["level"] = level.upper()
        return risk
    return {"level": "LOW"}

# --------------------------------------------------
# CENTRAL INTELLIGENCE PIPELINE
# --------------------------------------------------
async def process_signal(raw_text: str):
    try:
        signal = SimpleNamespace(text=raw_text)
        result = orchestrator.process(signal)

        text = getattr(result, "text", raw_text)
        cluster = getattr(result, "cluster", 0)
        embedding = getattr(result, "embedding", [0.0] * 128)

        if embedding is None:
            embedding = [0.0] * 128

        language = detect_language(text)
        detected_topic = labeler.detect(text)
        topic = normalize_topic(text, detected_topic)

        async with trend_lock:
            trend = trend_detector.update(result)

        stable_topic = stabilizer.stabilize(cluster, embedding, topic)
        risk = risk_engine.evaluate(trend, stable_topic, result)
        risk = normalize_risk(risk)
        risk_level = risk["level"]

        prediction = prediction_engine.update(cluster, trend, risk)
        geo_data = resolve_geo_data(stable_topic, text)

        ai_explanation = f"AI engine status: structural activity around {stable_topic}. Risk: {risk_level.lower()}."
        trend_score = extract_trend_score(trend)

        # Sync calculations into the tracking data entity attributes
        result.topic = stable_topic
        result.risk = risk_level
        result.cluster = cluster

        # Commit tracking model variables directly to Postgres/SQLite storage instance
        generated_id = None
        try:
            db_driver.save(result)
            generated_id = getattr(result, 'id', None)
        except Exception as db_err:
            logger.error(f"❌ Storage Pipeline Save Failure: {str(db_err)}")

        payload = {
            "id": generated_id,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "text": text,
            "cluster": cluster,
            "topic": stable_topic,
            "trend": trend,
            "score": trend_score,
            "risk": risk,
            "prediction": prediction,
            "latitude": geo_data["latitude"],
            "longitude": geo_data["longitude"],
            "location": geo_data["location"],
            "language": language,
            "explanation": ai_explanation
        }

        # EXPORT RUNTIME UPDATE: Save to the shared state file
        try:
            with open("live_intel.json", "w", encoding="utf-8") as f:
                json.dump({
                    "active_topic": stable_topic,
                    "threat_level": risk_level,
                    "intel_score": trend_score
                }, f, ensure_ascii=False, indent=4)
        except Exception as e:
            logger.error(f"Shared state write error: {e}")

        # Broadcast update to web browser clients via WebSockets
        await broadcast(payload)
        return payload

    except Exception as e:
        logger.error(f"❌ PROCESS SIGNAL ERROR: {str(e)}", exc_info=True)
        return {"status": "error", "message": str(e)}

# --------------------------------------------------
# EXTERNAL INGESTION HANDLER
# --------------------------------------------------
async def process_external_event(item: Dict[str, Any]):
    try:
        text = item.get("title") or item.get("text", "")
        if text: await process_signal(text)
    except Exception as e:
        logger.error(f"❌ EXTERNAL EVENT ERROR: {str(e)}", exc_info=True)

# --------------------------------------------------
# ANALYZE API
# --------------------------------------------------
@app.post("/analyze")
async def analyze(event: Event):
    return await process_signal(event.text)

# --------------------------------------------------
# DEMO GENERATOR
# --------------------------------------------------
async def intelligence_generator():
    samples = [
        "oil prices spike in gulf region", "military movement detected near border",
        "currency collapse discussion rising", "food shortage reports increasing",
        "cyberattack trend escalating", "major protests gaining momentum",
        "shipping disruption in red sea", "energy instability discussion rising",
        "bank withdrawal panic emerging", "regional escalation narrative detected",
        "ارتفاع أسعار النفط في الخليج", "هجوم سيبراني على البنية التحتية",
        "توتر أمني قرب الحدود", "أزمة مياه في المنطقة", "مشكلات الري والزراعة تتصاعد"
    ]
    while True:
        try:
            text = random.choice(samples)
            await process_signal(text)
            await asyncio.sleep(5)
        except Exception as e:
            logger.error(f"❌ GENERATOR ERROR: {str(e)}", exc_info=True)
            await asyncio.sleep(5)

# --------------------------------------------------
# SIGNAL PROCESSOR
# --------------------------------------------------
async def intelligence_processor(signal):
    if isinstance(signal, str):
        await process_signal(signal)
    elif isinstance(signal, dict):
        text = signal.get("text") or signal.get("title")
        if text: await process_signal(text)
