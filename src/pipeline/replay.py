from __future__ import annotations

from typing import List

from pipeline.events import MarketEvent
from pipeline.wal import read_events


def replay_events() -> List[MarketEvent]:
    return read_events()
