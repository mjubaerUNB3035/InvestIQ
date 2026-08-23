from dataclasses import dataclass
from datetime import datetime


@dataclass
class Stock:
    symbol: str
    price: float
    volume: int
    timestamp: datetime