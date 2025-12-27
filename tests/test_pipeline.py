from pathlib import Path

from pipeline.events import MarketEvent
from pipeline.feed import generate_feed
from pipeline.wal import initialize_wal, append_event, read_events


def test_feed_wal_replay_round_trip(tmp_path: Path):
    wal_path = tmp_path / "events.log"
    initialize_wal(wal_path)

    events = list(generate_feed(symbol="AAPL", count=100))

    for event in events:
        append_event(event)

    replayed = read_events()

    assert events == replayed


def test_sequence_violation_detected(tmp_path: Path):
    wal_path = tmp_path / "events.log"
    initialize_wal(wal_path)

    e1 = MarketEvent(
        seq=1,
        ts=1,
        symbol="AAPL",
        event_type="ADD",
        payload={}
    )

    e2 = MarketEvent(
        seq=1,  # duplicate sequence number
        ts=2,
        symbol="AAPL",
        event_type="ADD",
        payload={}
    )

    append_event(e1)

    try:
        append_event(e2)
        assert False, "Expected ValueError for duplicate sequence number"
    except ValueError:
        pass
