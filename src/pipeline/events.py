from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict


@dataclass(frozen=True)
class MarketEvent:
    seq: int
    ts: int
    symbol: str
    event_type: str
    payload: Dict[str, Any]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "seq": self.seq,
            "ts": self.ts,
            "symbol": self.symbol,
            "event_type": self.event_type,
            "payload": self.payload,
        }

    @staticmethod
    def from_dict(data: Dict[str, Any]) -> "MarketEvent":
        return MarketEvent(
            seq=data["seq"],
            ts=data["ts"],
            symbol=data["symbol"],
            event_type=data["event_type"],
            payload=data["payload"],
        )
