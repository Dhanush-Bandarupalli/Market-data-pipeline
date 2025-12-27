from __future__ import annotations

from typing import Iterable, List

from pipeline.events import MarketEvent


_EVENT_TYPES = ("ADD", "TRADE", "CANCEL")


def generate_feed(
    count: int,
    *,
    start_seq: int = 1,
    start_ts: int = 1,
    symbol: str = "TEST",
) -> List[MarketEvent]:
    if count < 0:
        raise ValueError("count must be non-negative")
    if start_seq < 0:
        raise ValueError("start_seq must be non-negative")
    if start_ts < 0:
        raise ValueError("start_ts must be non-negative")
    if not symbol:
        raise ValueError("symbol must be non-empty")

    events: List[MarketEvent] = []
    for i in range(count):
        seq = start_seq + i
        ts = start_ts + i
        event_type = _EVENT_TYPES[i % len(_EVENT_TYPES)]
        payload = {
            "price": 100 + (seq % 10),
            "qty": 1 + (seq % 5),
            "side": "BUY" if seq % 2 == 0 else "SELL",
        }
        events.append(
            MarketEvent(
                seq=seq,
                ts=ts,
                symbol=symbol,
                event_type=event_type,
                payload=payload,
            )
        )
    return events


def iter_feed(
    count: int,
    *,
    start_seq: int = 1,
    start_ts: int = 1,
    symbol: str = "TEST",
) -> Iterable[MarketEvent]:
    return generate_feed(count, start_seq=start_seq, start_ts=start_ts, symbol=symbol)
