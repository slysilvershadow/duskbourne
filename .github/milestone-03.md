Milestone 03 — World simulation loop, scheduler, time-stepping & persistence

Status: Not Started

Acceptance criteria:
- Deterministic time-stepped simulation loop (fixed and variable timestep options) integrated with ECS World
- Scheduler implemented to run systems and events in correct order with priorities and tick control
- Event system for queued events, delayed events, and one-shot triggers with unit tests
- Persistence: save/load world checkpoints (YAML/JSON) and snapshot/restore capability
- End-to-end integration test: load scenario, run for N ticks, checkpoint, restore, and assert determinism

Tasks:
- Implement simulation loop runner: sim/run.py (tick loop, CLI flags for timestep and duration)
- Implement Scheduler and TickManager: sim/scheduler.py (priority queues, deterministic ordering)
- Implement EventQueue and event types: sim/events.py (delayed, recurring, immediate)
- Add persistence utilities: sim/io/checkpoint.py (save/load world snapshots)
- Add integration example: data/examples/loop_demo.yaml and scripts to run restore tests
- Add unit and integration tests: tests/test_scheduler.py, tests/test_events.py, tests/test_checkpoint.py, tests/integration_determinism.py

Files to change/add:
- sim/run.py (expanded runner)
- sim/scheduler.py
- sim/events.py
- sim/io/checkpoint.py
- data/examples/loop_demo.yaml
- tests/test_scheduler.py, tests/test_events.py, tests/test_checkpoint.py, tests/integration_determinism.py

References: DuskbourneHeir documentation (simulation architecture, determinism, checkpointing), README guidance

Notes: Keep deterministic seeds and explicit ordering; keep interfaces simple for later composition with AI, genetics, and visualization modules.