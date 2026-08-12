import datetime
from sqlalchemy import create_engine, Column, Integer, String, DateTime, Text
from sqlalchemy.orm import declarative_base, sessionmaker

# Default fallback to high-speed file storage for rapid processing
DATABASE_URL = "sqlite:///./trends.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

# ==============================================================================
# REAL DATA LAYER MODEL
# ==============================================================================
class DBSignal(Base):
    __tablename__ = "signals"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    text = Column(Text, nullable=False)
    dialect = Column(String, default="msa")
    sentiment = Column(String, default="neutral")
    cluster = Column(Integer, nullable=True)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

# Ensure database tables exist automatically upon system boot
Base.metadata.create_all(bind=engine)

# ==============================================================================
# INFRASTRUCTURE CONTROLLER FOR SYSTEM FACTORY
# ==============================================================================
class PostgresDB:
    def __init__(self):
        self.Session = SessionLocal

    def save(self, signal):
        """Saves an incoming operational stream signal directly to historical disk storage."""
        db = self.Session()
        try:
            db_signal = DBSignal(
                text=getattr(signal, 'text', str(signal)),
                dialect=getattr(signal, 'dialect', 'msa'),
                sentiment=getattr(signal, 'sentiment', 'neutral'),
                cluster=getattr(signal, 'cluster', None)
            )
            db.add(db_signal)
            db.commit()
            db.refresh(db_signal)

            # Map the true auto-incremented database ID back to the active signal object
            signal.id = db_signal.id
            return db_signal
        except Exception as e:
            db.rollback()
            raise e
        finally:
            db.close()

    def get_recent_signals(self, limit=30):
        """Fetches the latest telemetry records to populate the UI upon initial connection."""
        db = self.Session()
        try:
            return db.query(DBSignal).order_by(DBSignal.timestamp.desc()).limit(limit).all()
        finally:
            db.close()

    def get_signal_by_id(self, signal_id: int):
        """Fetches explicit details for interactive UI modal lookups."""
        db = self.Session()
        try:
            return db.query(DBSignal).filter(DBSignal.id == signal_id).first()
        finally:
            db.close()
