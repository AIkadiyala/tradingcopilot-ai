from dataclasses import dataclass
from typing import Any, Dict


@dataclass
class IndicatorSignal:
    name: str
    signal: str          # Bullish / Bearish / Neutral
    strength: int        # -100 to +100
    confidence: int      # 0 to 100
    reason: str
    details: Dict[str, Any]

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "signal": self.signal,
            "strength": self.strength,
            "confidence": self.confidence,
            "reason": self.reason,
            "details": self.details,
        }