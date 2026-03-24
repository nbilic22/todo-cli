from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class Task:
    title: str
    done: bool = False
    priority: str = "medium"  # low / medium / high
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    id: int = None