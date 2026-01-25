Milestone 01 — Core simulation, ECS, checkpointing, and demo runner

This milestone implements a minimal but working foundation for DuskbourneHeir's simulation core. It includes:

- Lightweight ECS with pydantic Component models and deterministic serialization (sim/ecs.py)
- Simple Movement components and a MovementSystem (sim/core.py)
- Deterministic Simulation runner with seeding and optional checkpoint writing (sim/core.py)
- JSON checkpoint save/load utilities (sim/state/checkpoint.py)
- CLI runner for YAML scenarios (tools/run_sim.py)
- An example scenario (data/examples/simple_scenario.yaml)
- Unit tests covering serialization, systems, simulation runs, and checkpointing

Usage

Run the example scenario:

python tools/run_sim.py data/examples/simple_scenario.yaml --checkpoint out.chk.json

References

See DuskbourneHeir design notes on emergent simulation and deterministic replays in the project documentation.
