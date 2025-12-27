from __future__ import annotations

from typing import Iterable

from pipeline.events import MarketEvent


def _validate_event_fields(event: MarketEvent) -> None:
    if not isinstance(event.seq, int):
        raise ValueError("seq must be int")
    if not isinstance(event.ts, int):
        raise ValueError("ts must be int")
    if not isinstance(event.symbol, str) or not event.symbol:
        raise ValueError("symbol must be non-empty str")
    if not isinstance(event.event_type, str) or not event.event_type:
        raise ValueError("event_type must be non-empty str")
    if not isinstance(event.payload, dict):
        raise ValueError("payload must be dict")


def validate_events(events: Iterable[MarketEvent]) -> None:
    expected_seq = None
    for event in events:
        _validate_event_fields(event)
        if expected_seq is None:
            expected_seq = event.seq
        if event.seq != expected_seq:
            raise ValueError("seq must be strictly increasing with no gaps")
        expected_seq += 1
