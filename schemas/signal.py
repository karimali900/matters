from dataclasses import dataclass
from datetime import datetime
from typing import Optional, List

@dataclass
class Signal:
    id: str
    text: str
    source: str
    country: str
    timestamp: datetime

    sentiment: float = 0.0
    risk_score: float = 0.0

    embedding: Optional[List[float]] = None
