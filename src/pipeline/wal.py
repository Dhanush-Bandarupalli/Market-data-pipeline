from pathlib import Path
from typing import List, Optional
import json

from .events import MarketEvent
from .validator import validate_events


class WAL:
    """
    Append-only write-ahead log.

    IMPORTANT INVARIANTS:
    - No file I/O at import time
    - Append-only
    - Sequence numbers strictly increasing
    """

    def __init__(self, path: Path):
        self.path = path

    def append(self, event: MarketEvent) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)

        last_seq: Optional[int] = None

        if self.path.exists():
            with self.path.open("r", encoding="utf-8") as f:
                for line in f:
                    data = json.loads(line)
                    last_seq = data["seq"]

        if last_seq is not None and event.seq <= last_seq:
            raise ValueError("Sequence number must be strictly increasing")

        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(event.__dict__) + "\n")

    def read_all(self) -> List[MarketEvent]:
        if not self.path.exists():
            return []

        events: List[MarketEvent] = []

        with self.path.open("r", encoding="utf-8") as f:
            for line in f:
                data = json.loads(line)
                events.append(MarketEvent(**data))

        validate_events(events)
        return events


# -------- PUBLIC API (SPEC-REQUIRED) --------

_wal: Optional[WAL] = None


def initialize_wal(path: Path) -> None:
    global _wal
    _wal = WAL(path)


def append_event(event: MarketEvent) -> None:
    if _wal is None:
        raise RuntimeError("WAL not initialized")
    _wal.append(event)


def read_events() -> List[MarketEvent]:
    if _wal is None:
        raise RuntimeError("WAL not initialized")
    return _wal.read_all()
