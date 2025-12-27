# market-data-pipeline

This project implements a deterministic market data pipeline with a simulated feed, an append-only write-ahead log (WAL), validation guarantees, and deterministic replay.

Append-only design:
- Events are written to a file-backed WAL in append-only mode.
- No in-place updates are permitted.

Replay guarantees:
- Events are read from the WAL in their original order.
- Replay produces an identical event stream to the original append order.

Validation invariants:
- Sequence numbers are strictly increasing with no gaps.
- Required fields and types are enforced.
- Any corruption or invalid event causes a fast failure with ValueError.

Commands:
- `pip install -e .`
- `pytest`
- `python benches/bench_replay.py`
