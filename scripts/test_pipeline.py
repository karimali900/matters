import random
import time

from datetime import datetime, timezone
from sqlalchemy import create_engine, text

# =====================================================
# 🔌 DATABASE CONNECTION
# =====================================================

POSTGRES_URL = "postgresql://postgres:karim@localhost:5432/trendpulse"
engine = create_engine(POSTGRES_URL)

# =====================================================
# 📡 FAKE LIVE STREAM (replace later with X/Telegram/Facebook)
# =====================================================

STREAM = [
    "prices are rising in Egypt",
    "الدولار يرتفع في السوق المصري",
    "people complain about cost of living",
    "Saudi job market is improving",
    "ارتفاع أسعار الوقود في السعودية",
    "government announces new policies",
]

# =====================================================
# 🧠 SIMULATED INTELLIGENCE PROCESSOR
# =====================================================
def process_signal(text):

    return {
        "text": text,
        "timestamp": datetime.now(timezone.utc),
        "score": random.randint(20, 100)
    }
# =====================================================
# 💾 SAVE TO DATABASE
# =====================================================

def save_to_db(item):

    with engine.begin() as conn:
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS signals (
                id SERIAL PRIMARY KEY,
                text TEXT,
                score INT,
                timestamp TIMESTAMP
            )
        """))

        conn.execute(text("""
            INSERT INTO signals (text, score, timestamp)
            VALUES (:text, :score, :timestamp)
        """), item)

# =====================================================
# 🚀 RUN TEST PIPELINE
# =====================================================

def run_test():

    print("🚀 Starting Intelligence OS pipeline test...")

    for i in range(10):

        text = random.choice(STREAM)

        processed = process_signal(text)

        save_to_db(processed)

        print(f"✔ Saved: {processed['text']} | score={processed['score']}")

        time.sleep(0.3)

    print("\n✅ Pipeline test completed successfully")

# =====================================================
# ▶ EXECUTE
# =====================================================

if __name__ == "__main__":
    run_test()
