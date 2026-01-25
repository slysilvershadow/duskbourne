Milestone 02 — Entity behaviors, serialization, systems & basic AI agents

Status: Not Started

Acceptance criteria:
- Component serialization/deserialization implemented (YAML/JSON) with pydantic schema support
- Core systems implemented: MovementSystem, AISystem, HealthSystem, and Scheduler stub
- Basic agent behaviors (wander, seek, flee) implemented and demoable with sample YAML scenario
- Unit tests for systems, serialization, and simple agent behaviors
- Simulation loop integrates systems and loads entities from YAML

Tasks:
- Implement serialization utilities: sim/io/serializer.py (YAML/JSON + pydantic)
- Implement component classes and add serialization hooks: sim/components/*.py
- Implement core systems: sim/systems/movement.py, sim/systems/ai.py, sim/systems/health.py
- Add basic agent behaviors in sim/agents/behaviors.py and example agents in sim/agents/
- Add a sample scenario YAML in data/examples/agents_scenario.yaml
- Add unit tests: tests/test_systems.py, tests/test_serializer.py, tests/test_agents.py

Files to change/add:
- sim/io/serializer.py
- sim/components/*.py
- sim/systems/movement.py, sim/systems/ai.py, sim/systems/health.py
- sim/agents/behaviors.py, sim/agents/*.yaml
- data/examples/agents_scenario.yaml
- tests/test_systems.py, tests/test_serializer.py, tests/test_agents.py

References: DuskbourneHeir documentation (agent behavior design, component-driven serialization), README guidance

Notes: Keep modules small and well-documented, use deterministic seeds for agent RNGs, and ensure clear pydantic models for all serialized data.