
from sqlalchemy import create_engine, text
from semantic_engine import SemanticEngine

# =====================================================
# DB CONNECTION
# =====================================================

engine = create_engine(
    "postgresql://postgres:karim@localhost:5432/trendpulse"
)

# =====================================================
# LOAD DATA FROM DB
# =====================================================

def load_signals():

    with engine.connect() as conn:

        rows = conn.execute(text("SELECT text FROM signals")).fetchall()

    return [r[0] for r in rows]

# =====================================================
# RUN ENGINE
# =====================================================

def run():

    texts = load_signals()

    engine_ai = SemanticEngine()

    results = engine_ai.analyze(texts)

    print("\n🧠 SEMANTIC INTELLIGENCE OUTPUT\n")

    for r in results:

        print(f"\n🔵 Cluster {r['cluster_id']}")
        print(f"🔥 Strength: {r['strength']}")
        print(f"📦 Size: {r['size']}")

        for t in r["texts"]:
            print(" -", t)

# =====================================================
# EXECUTE
# =====================================================

if __name__ == "__main__":
    run()
