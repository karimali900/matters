from database import engine
from models.signals import Signal

Signal.metadata.create_all(bind=engine)

print("Database initialized")
