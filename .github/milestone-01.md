Milestone 01 — Project scaffold, ECS core, YAML loader & pydantic validation

Status: Not Started

Acceptance criteria:
- A minimal runnable Python project scaffold (package layout, setup, requirements.txt)
- ECS core implemented (entities, components, systems) with unit tests
- YAML data loader with pydantic-based schemas and validation
- A simple CLI entrypoint python -m sim.run that boots the ECS and loads sample YAML

Tasks:
- Create package structure: sim/, sim/ecs.py, sim/run.py, tests/
- Implement ECS core (Entity, Component, System, World) with docs and docstrings
- Define pydantic models for YAML data and write loader utils
- Add sample YAML data files in data/examples/
- Add unit tests for ECS and loader

Files to change/add:
- sim/ecs.py
- sim/run.py
- sim/io/yaml_loader.py
- data/examples/*.yaml
- tests/test_ecs.py, tests/test_loader.py
- requirements.txt, pyproject.toml or setup.cfg

References: DuskbourneHeir documentation (architecture & data-driven design), README guidance

Notes: Start here; use deterministic seeds and keep modules small and well-documented.