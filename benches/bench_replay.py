import time
from pathlib import Path

from pipeline.feed import generate_feed
from pipeline.wal import initialize_wal, append_event, read_events
from pipeline.events import MarketEvent


def main():
    wal_path = Path("bench_wal.log")

    # Always start with a clean WAL
    if wal_path.exists():
        wal_path.unlink()

    initialize_wal(wal_path)

    # Generate feed
    raw_events = list(generate_feed(symbol="AAPL", count=100_000))

    # IMPORTANT:
    # Re-sequence events so seq is strictly increasing.
    # Benchmarks should never depend on feed internals.
    events = [
        MarketEvent(
            seq=i + 1,
            ts=event.ts,
            symbol=event.symbol,
            event_type=event.event_type,
            payload=event.payload,
        )
        for i, event in enumerate(raw_events)
    ]

    start = time.perf_counter()

    for event in events:
        append_event(event)

    replayed = read_events()

    elapsed = time.perf_counter() - start

    print(f"total events: {len(replayed)}")
    print(f"elapsed seconds: {elapsed:.4f}")
    print(f"events per second: {len(replayed) / elapsed:,.0f}")


if __name__ == "__main__":
    main()
