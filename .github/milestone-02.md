Milestone 02 — Core simulation loop, scheduler, deterministic RNG, logging & config

Status: Not Started

Acceptance criteria:
- A deterministic main simulation loop that advances ticks/frames and schedules systems
- A pluggable scheduler (fixed-step and event-driven) with tests
- Deterministic RNG seeding and utilities for reproducible runs
- Centralized logging and structured run-time config loading (YAML + env override)
- CLI flags to run headless and to run with a sample scenario loaded

Tasks:
- Implement sim/core.py with Simulation, Scheduler, and Runner abstractions
- Add deterministic RNG utilities (sim/util/rng.py) and seeds in config
- Create schedulers: FixedStepScheduler and EventScheduler with unit tests
- Centralize logging (sim/logging.py) and add structured log formatting
- Add config loader with environment overrides (sim/config.py)
- Add CLI flags to sim/run.py to start simulations in headless or interactive mode
- Add tests: tests/test_simulation.py, tests/test_scheduler.py

Files to change/add:
- sim/core.py
- sim/config.py
- sim/util/rng.py
- sim/schedulers.py
- sim/logging.py
- sim/run.py (CLI flags)
- tests/test_simulation.py, tests/test_scheduler.py

References: DuskbourneHeir documentation (determinism, data-driven design, run orchestration)

Notes: Keep modules small and well-documented. Use deterministic seeds by default; allow overrides via CLI and YAML. Include minimal examples in data/examples and record run metadata to results/ with timestamps and seed info. 🐣✨