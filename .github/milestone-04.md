Milestone 04 — Visualization, logging, telemetry & debug tooling

Status: Not Started

Acceptance criteria:
- Lightweight visualization backend to render simulation state snapshots (frames) to images and an optional simple web UI for live viewing.
- Structured logging and telemetry pipeline: configurable log levels, JSON logs, metrics collection (timers, counters, histograms).
- Debug tooling for snapshots, replay, and visual diffing between checkpoints.
- Unit and integration tests for visualization output, logging format, and metrics instrumentation.

Tasks:
- Add visualization module: sim/visualize/frame_renderer.py (PNG/SVG backends) and sim/visualize/webview.py (simple Flask or FastAPI preview server).
- Add logging & telemetry utilities: sim/logging/config.py, sim/telemetry/metrics.py (prometheus client wrappers optional).
- Implement snapshot diffing and replay tooling: sim/debug/replay.py, sim/debug/diff.py
- Add example visualization scenarios and reference scripts: data/examples/visual_demo.yaml and tools/run_visual_demo.py
- Add tests: tests/test_visualize.py, tests/test_logging.py, tests/test_telemetry.py, tests/test_replay.py

Files to change/add:
- sim/visualize/frame_renderer.py, sim/visualize/webview.py
- sim/logging/config.py, sim/telemetry/metrics.py
- sim/debug/replay.py, sim/debug/diff.py
- data/examples/visual_demo.yaml, tools/run_visual_demo.py
- tests/test_visualize.py, tests/test_logging.py, tests/test_telemetry.py, tests/test_replay.py

References: DuskbourneHeir documentation (visualization & observability guidelines), README guidance

Notes: Keep visualization decoupled from core simulation (export sanitized snapshots); keep telemetry optional and pluggable so headless CI runs remain fast and deterministic. Use deterministic seeds and explicit timestamps for replay fidelity.