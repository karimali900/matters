from dataclasses import dataclass, field
from typing import Any, List, Dict, Optional

@dataclass
class Signal:
    text: str
    embedding: List[float] = field(default_factory=list)
    sentiment: Optional[float] = None
    entities: List[str] = field(default_factory=list)
    dialect: Optional[str] = None
    topic: Optional[str] = None
    cluster: Optional[int] = None
    risk_score: Optional[float] = None
    metadata: Dict[str, Any] = field(default_factory=dict)
