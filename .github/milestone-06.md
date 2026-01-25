Milestone 06 — Social systems, resource economy, NPCs & emergent behavior

Status: Not Started

Acceptance criteria:
- Resource and economy layer implemented (resources, inventories, production/consumption rules) with pydantic-serializable models
- NPC social constructs: factions, relationships, trade, and reputation systems integrated with ECS
- Systems for crafting, resource gathering, and processing with clear interfaces for balancing and tuning
- Emergent behavior testbed: scenarios demonstrating trade routes, resource scarcity responses, and faction dynamics
- Unit and integration tests covering economy rules, inventory persistence, and social interaction outcomes

Tasks:
- Add resource & inventory models: sim/economy/resources.py, sim/economy/inventory.py
- Implement economic systems: sim/systems/economy.py, sim/systems/crafting.py, sim/systems/trade.py
- Implement faction & social systems: sim/social/faction.py, sim/social/relations.py, sim/social/trade_protocols.py
- Add example scenarios: data/examples/economy_demo.yaml, data/examples/faction_demo.yaml
- Add tests: tests/test_economy.py, tests/test_inventory.py, tests/test_social.py, tests/integration_economy.py
- Document design & balancing guidelines: docs/economy.md

References: DuskbourneHeir documentation (social systems, emergent gameplay, data-driven economy), README guidance

Notes: Keep economy decoupled from core ECS logic; model resources and transactions as events for deterministic replay; use explicit seeds and logging for balancing experiments.