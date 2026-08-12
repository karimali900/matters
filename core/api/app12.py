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
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
# --------------------------------------------------
# DATABASE STORAGE IMPORT
# --------------------------------------------------
from storage.relational.postgres import PostgresDB

# --------------------------------------------------
# INGESTION & RUNTIME IMPORTS (🔥 ADD THIS BLOCK BACK)
# --------------------------------------------------
from core.ingestion.scheduler import intelligence_loop
from core.ingestion.rss_ingestor import detect_language
from core.runtime.runtime import start_runtime

# --------------------------------------------------
# BACKGROUND TASKS & THREADS
# --------------------------------------------------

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
os.environ["HF_TOKEN"] = "hf_x"
# --------------------------------------------------
# BACKGROUND TASKS & THREADS
# --------------------------------------------------
def run_ingestion_thread():
    """Runs the blocking RSS loop in an isolated event loop."""
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(intelligence_loop(intelligence_processor))

async def social_media_listener():
    """Simulates a live connection to Telegram and X (Twitter) APIs"""
    social_sources = ["Telegram (OSINT Group)", "X/Twitter (GeoTag)", "Reddit (r/Conflict)"]
    keywords = ["troop movement", "protest", "cyber breach", "supply chain issue", "drone activity", "border tension"]

    while True:
        try:
            source = random.choice(social_sources)
            keyword = random.choice(keywords)
            simulated_post = f"[{source}] ALERT: New chatter detected regarding {keyword} near critical infrastructure."

            await process_signal(simulated_post)
            await asyncio.sleep(random.randint(15, 30))
        except Exception as e:
            logger.error(f"Social Media Ingestion Error: {e}")
            await asyncio.sleep(10)

async def intelligence_generator():
    """Generates synthetic high-priority alerts for testing"""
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
            await asyncio.sleep(10)
        except Exception as e:
            logger.error(f"❌ GENERATOR ERROR: {str(e)}", exc_info=True)
            await asyncio.sleep(5)

# --------------------------------------------------
# LIFESPAN MANAGEMENT
# --------------------------------------------------
@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("🚀 Starting Intelligence Platform")

    start_runtime()
    signal_bus.register(intelligence_processor)
    asyncio.create_task(signal_bus.start())

    # Start ingestion threads and tasks
    threading.Thread(target=run_ingestion_thread, daemon=True).start()
    asyncio.create_task(intelligence_generator())
    asyncio.create_task(social_media_listener())
    asyncio.create_task(start_cron_scheduler())

    logger.info("✅ Intelligence Platform Online (All Pipelines Active)")

    yield

    logger.info("🛑 Shutting down platform")
    clients.clear()

# --------------------------------------------------
# APP INIT
# --------------------------------------------------
app = FastAPI(
    title="Realtime Intelligence Platform",
    version="2.0.0",
    lifespan=lifespan
)
templates = Jinja2Templates(directory="core/api/templates")

# --------------------------------------------------
# GLOBAL STATE & CORE ENGINES
# --------------------------------------------------
clients: Set[WebSocket] = set()
trend_lock = asyncio.Lock()

orchestrator = build_system()
trend_detector = TrendDetector()
labeler = TopicLabeler()
risk_engine = RiskEngine()
prediction_engine = PredictionEngine()
stabilizer = ClusterStabilizer()
db_driver = PostgresDB()

class Event(BaseModel):
    text: str

# --------------------------------------------------
# AUTOMATED EMAIL REPORTING ENGINE (WITH EXCEPTION PROPAGATION)
# --------------------------------------------------
def send_intelligence_report(audience_type="management"):
    """
    Generates and sends an HTML intelligence summary.
    Raises errors explicitly to prevent silent UI false positives.
    """

    recipient_email = "90.karim@gmail.com"
    SMTP_SERVER = "smtp.gmail.com"
    SMTP_PORT = 587
    EMAIL_USER = "90.karim@gmail.com"  # <--- REPLACE WITH YOUR GMAIL
    EMAIL_PASS = "rakpehjuldjyzazr"
    # Explicit safety validation check
    if "YOUR_" in sender_email or "YOUR_" in sender_password:
        raise ValueError("SMTP Credentials Missing: Please set your Google App Password configuration inside app.py.")

    logger.info(f"📧 Generating {audience_type.upper()} intelligence report...")

    # 1. Gather Current Intelligence State
    live_topic, live_threat, live_score = "Unknown", "LOW", 0
    if os.path.exists("live_intel.json"):
        try:
            with open("live_intel.json", "r", encoding="utf-8") as f:
                data = json.load(f)
                live_topic = data.get("active_topic", live_topic)
                live_threat = data.get("threat_level", live_threat)
                live_score = data.get("intel_score", live_score)
        except Exception:
            pass
def send_email_alert(subject, body):
    if not EMAIL_USER or not EMAIL_PASS or EMAIL_PASS == "xxxx xxxx xxxx xxxx":
        raise ValueError("SMTP Credentials Missing: Please set your Google App Password configuration inside app.py.")

    msg = MIMEMultipart()
    msg['From'] = EMAIL_USER
    msg['To'] = EMAIL_USER
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))

    server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
    server.starttls()
    server.login(EMAIL_USER, EMAIL_PASS)
    server.send_message(msg)
    server.quit()
    # 2. Fetch recent database tracking signals
    try:
        recent_signals = db_driver.get_recent_signals(limit=5)
        signals_html = ""
        for sig in recent_signals:
            color = "#ef4444" if sig.sentiment == "NEGATIVE" else "#94a3b8"
            signals_html += f"""
            <div style="border-left: 4px solid {color}; padding: 10px; margin-bottom: 10px; background: #f8fafc;">
                <p style="margin: 0; font-size: 12px; color: #64748b;">ID: {sig.id} | Dialect: {sig.dialect.upper()}</p>
                <p style="margin: 5px 0 0 0; font-size: 14px;"><strong>{sig.text}</strong></p>
            </div>
            """
    except Exception as e:
        signals_html = f"<p>Error fetching historical records: {e}</p>"

    # 3. Format Template Content
    subject_prefix = "[STRICTLY CONFIDENTIAL]" if audience_type == "management" else "[OSINT SUMMARY]"
    html_content = f"""
    <html>
    <body style="font-family: Arial, sans-serif; color: #334155; max-width: 600px; margin: 0 auto; padding: 20px;">
        <div style="background: #0f172a; padding: 20px; border-radius: 8px 8px 0 0; color: white;">
            <h2 style="margin: 0; color: #38bdf8;">🛰️ AUTOMATED INTELLIGENCE BRIEFING</h2>
            <p style="margin: 5px 0 0 0; font-size: 12px; color: #94a3b8;">Generated: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S')} UTC</p>
        </div>
        <div style="border: 1px solid #cbd5e1; border-top: none; padding: 20px; border-radius: 0 0 8px 8px;">
            <h3 style="border-bottom: 2px solid #e2e8f0; padding-bottom: 5px;">Primary Metrics</h3>
            <table style="width: 100%; text-align: left; margin-bottom: 20px;">
                <tr><th>Target Vector:</th><td style="color: #0284c7; font-weight: bold;">{live_topic.upper()}</td></tr>
                <tr><th>Threat Level:</th><td style="color: {'#ef4444' if live_threat in ['HIGH', 'CRITICAL'] else '#10b981'}; font-weight: bold;">{live_threat.upper()}</td></tr>
                <tr><th>System Intel Score:</th><td>{live_score} / 100</td></tr>
            </table>
            <h3 style="border-bottom: 2px solid #e2e8f0; padding-bottom: 5px;">Latest Intercepted Signals</h3>
            {signals_html}
        </div>
    </body>
    </html>
    """

    msg = MIMEMultipart("alternative")
    msg["Subject"] = f"{subject_prefix} Sector Threat Level: {live_threat}"
    msg["From"] = sender_email
    msg["To"] = recipient_email
    msg.attach(MIMEText(html_content, "html"))

    # Transport Execution without swallowing runtime faults
    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, sender_password)
        server.sendmail(sender_email, recipient_email, msg.as_string())
        server.quit()
        logger.info(f"✅ Intelligence report successfully dispatched to {recipient_email}")
    except Exception as smtp_err:
        logger.error(f"❌ SMTP Transport Execution Failure: {smtp_err}")
        raise RuntimeError(f"SMTP Connection Protocol Failed: {str(smtp_err)}")

# --------------------------------------------------
# WEB ROUTES
# --------------------------------------------------
@app.post("/api/report/send")
async def report_send(audience: str = "management"):
    try:
        # Example: Fetch your latest intel from a local file or variable
        # logic here to generate the report body
        report_content = "OSINT Intelligence Briefing generated at " + datetime.now().isoformat()

        send_email_alert("Urgent: OSINT Intel Briefing", report_content)
        return {"status": "success", "message": "Briefing dispatched"}
    except Exception as e:
        logger.error(f"Manual processing caught structural fault: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    live_topic, live_threat, live_score = "geopolitics", "LOW", 0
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
        request=request, name="index.html",
        context={"active_topic": live_topic, "threat_level": live_threat, "intel_score": live_score}
    )

@app.get("/api/signals")
async def fetch_historical_signals():
    try:
        records = db_driver.get_recent_signals(limit=40)
        return [{
            "id": r.id, "text": r.text, "dialect": r.dialect,
            "sentiment": r.sentiment, "cluster": r.cluster,
            "timestamp": r.timestamp.strftime("%Y-%m-%d %H:%M:%S")
        } for r in records]
    except Exception as e:
        logger.error(f"❌ Error fetching historical signals: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/signals/{signal_id}")
async def get_signal_details(signal_id: int):
    try:
        record = db_driver.get_signal_by_id(signal_id)
        if not record: raise HTTPException(status_code=404, detail="Signal not found")
        return {
            "id": record.id, "text": record.text,
            "dialect": record.dialect.upper() if record.dialect else "MSA",
            "sentiment": record.sentiment.upper() if record.sentiment else "NEUTRAL",
            "cluster": f"Cluster Group Vector #{record.cluster}" if record.cluster is not None else "Unassigned",
            "timestamp": record.timestamp.strftime("%Y-%m-%d %H:%M:%S")
        }
    except HTTPException: raise
    except Exception as e:
        logger.error(f"❌ Error retrieving specific signal: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health():
    return {"status": "online", "connected_clients": len(clients), "timestamp": datetime.now(timezone.utc).isoformat()}

# --------------------------------------------------
# WEBSOCKET & BROADCAST HANDLERS
# --------------------------------------------------
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    clients.add(websocket)
    try:
        while True:
            try:
                await asyncio.wait_for(websocket.receive_text(), timeout=60)
            except asyncio.TimeoutError:
                await websocket.send_json({"type": "heartbeat"})
            except WebSocketDisconnect:
                break
    except Exception: pass
    finally: clients.discard(websocket)

async def broadcast(message: Dict[str, Any]):
    dead = set()
    for client in list(clients):
        try: await client.send_json(message)
        except Exception: dead.add(client)
    for d in dead: clients.discard(d)

# --------------------------------------------------
# PIPELINE UTILS
# --------------------------------------------------
def normalize_topic(text: str, detected_topic: str) -> str:
    topic = (detected_topic or "").lower()
    arabic_topics = {
        "نفط": "energy", "بترول": "energy", "غاز": "energy", "احتجاجات": "civil unrest", "مظاهرات": "civil unrest",
        "حرب": "security", "هجوم": "security", "عسكري": "security", "اقتصاد": "economy", "بنك": "finance",
        "عملة": "finance", "زراعة": "agriculture", "محاصيل": "agriculture", "ري": "water security",
        "سد": "water security", "هجوم سيبراني": "cyber", "اختراق": "cyber"
    }
    for ar_word, mapped_topic in arabic_topics.items():
        if ar_word in text: return mapped_topic

    known = {"energy", "security", "finance", "cyber", "geopolitics", "economy", "agriculture", "water security", "civil unrest"}
    if topic in known: return topic
    t = text.lower()
    if any(w in t for w in ["oil", "fuel", "gas", "energy"]): return "energy"
    if any(w in t for w in ["attack", "military", "war", "missile", "troop"]): return "security"
    if any(w in t for w in ["bank", "currency", "economy", "inflation"]): return "finance"
    if any(w in t for w in ["hack", "cyber", "malware", "breach"]): return "cyber"
    if any(w in t for w in ["farm", "crop", "irrigation", "harvest"]): return "agriculture"
    if any(w in t for w in ["water", "dam", "river"]): return "water security"
    if any(w in t for w in ["protest", "riot", "unrest"]): return "civil unrest"
    return "geopolitics"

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
    if "red sea" in t or "shipping" in t: return {"latitude": 12.1642, "longitude": 43.4357, "location": "Bab-el-Mandeb Strait"}
    if "border" in t: return {"latitude": 32.7157, "longitude": -117.1611, "location": "Border Monitoring Zone"}
    return topic_coordinates.get(topic.lower(), {"latitude": 0.0, "longitude": 0.0, "location": "Global Intelligence Grid"})

def extract_trend_score(trend: Any) -> int:
    if isinstance(trend, dict):
        if score := trend.get("score", trend.get("value", 0)): return int(score)
    if hasattr(trend, "score"): return int(getattr(trend, "score", 0))
    if hasattr(trend, "value"): return int(getattr(trend, "value", 0))
    return random.randint(25, 85)

def normalize_risk(risk: Any) -> Dict[str, Any]:
    if isinstance(risk, dict):
        risk["level"] = (risk.get("level") or risk.get("risk") or "LOW").upper()
        return risk
    return {"level": "LOW"}

# --------------------------------------------------
# CENTRAL INTELLIGENCE SIGNAL PIPELINE
# --------------------------------------------------
async def process_signal(raw_text: str):
    try:
        signal = SimpleNamespace(text=raw_text)
        result = orchestrator.process(signal)

        text = getattr(result, "text", raw_text)
        cluster = getattr(result, "cluster", 0)
        embedding = getattr(result, "embedding", [0.0] * 128) or [0.0] * 128

        language = detect_language(text)
        detected_topic = labeler.detect(text)
        topic = normalize_topic(text, detected_topic)

        async with trend_lock: trend = trend_detector.update(result)

        stable_topic = stabilizer.stabilize(cluster, embedding, topic)
        risk = normalize_risk(risk_engine.evaluate(trend, stable_topic, result))
        risk_level = risk["level"]
        prediction = prediction_engine.update(cluster, trend, risk)
        geo_data = resolve_geo_data(stable_topic, text)
        trend_score = extract_trend_score(trend)

        result.topic = stable_topic
        result.risk = risk_level
        result.cluster = cluster

        generated_id = None
        try:
            db_driver.save(result)
            generated_id = getattr(result, 'id', None)
        except Exception as db_err:
            logger.error(f"❌ Storage Pipeline Save Failure: {str(db_err)}")

        payload = {
            "id": generated_id, "timestamp": datetime.now(timezone.utc).isoformat(),
            "text": text, "cluster": cluster, "topic": stable_topic, "trend": trend,
            "score": trend_score, "risk": risk, "prediction": prediction,
            "latitude": geo_data["latitude"], "longitude": geo_data["longitude"],
            "location": geo_data["location"], "language": language,
            "explanation": f"AI engine status: structural activity around {stable_topic}. Risk: {risk_level.lower()}."
        }

        try:
            with open("live_intel.json", "w", encoding="utf-8") as f:
                json.dump({"active_topic": stable_topic, "threat_level": risk_level, "intel_score": trend_score}, f, ensure_ascii=False, indent=4)
        except Exception as e: logger.error(f"Shared state write error: {e}")

        await broadcast(payload)
        return payload

    except Exception as e:
        logger.error(f"❌ PROCESS SIGNAL ERROR: {str(e)}", exc_info=True)
        return {"status": "error", "message": str(e)}

async def process_external_event(item: Dict[str, Any]):
    try:
        text = item.get("title") or item.get("text", "")
        if text: await process_signal(text)
    except Exception: pass

async def intelligence_processor(signal):
    if isinstance(signal, str): await process_signal(signal)
    elif isinstance(signal, dict):
        text = signal.get("text") or signal.get("title")
        if text: await process_signal(text)
