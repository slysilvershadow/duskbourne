Milestone 05 — Genetics, evolution, population management & fitness evaluation

Status: Not Started

Acceptance criteria:
- A modular evolutionary framework to evolve agent parameters/behaviors (GA scaffold)
- Population management, selection strategies (roulette, tournament), crossover & mutation operators
- Fitness function interfaces and example fitnesses (survival time, resource collection, goal achievement)
- Integration with simulation runner: run evolutionary experiments by loading scenarios and evaluating populations with deterministic seeds
- Support for checkpointing and resume of evolutionary runs, plus unit tests and reproducible scripts

Tasks:
- Add evolution core: sim/evolution/core.py (Population, Genome, Evaluator, Selection)
- Add genetic operators: sim/evolution/operators.py (crossover, mutation, initialization)
- Add evolutionary experiments runner: tools/run_evolution.py and sim/evolution/runner.py
- Add example experiment YAML: data/examples/evolution_experiment.yaml
- Add simple learners scaffolding: sim/learners/basic_ga.py, sim/learners/neat_stub.py
- Add tests: tests/test_evolution_core.py, tests/test_operators.py, tests/test_integration_evolution.py
- Document algorithm choices and parameter defaults in docs/evolution.md

Files to change/add:
- sim/evolution/core.py, sim/evolution/operators.py, sim/evolution/runner.py
- sim/learners/basic_ga.py, sim/learners/neat_stub.py
- tools/run_evolution.py, data/examples/evolution_experiment.yaml
- tests/test_evolution_core.py, tests/test_operators.py, tests/test_integration_evolution.py
- docs/evolution.md

References: DuskbourneHeir documentation (evolutionary approaches, evaluators, reproducibility)

Notes: Keep stochastic elements seeded and abstract randomness behind RNG objects. Design Genome as simple serializable pydantic model to compose with ECS components. Keep APIs composable and well-documented.