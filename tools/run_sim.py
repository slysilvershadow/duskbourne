"""
Simple CLI to run a scenario YAML using the Simulation class.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, List

import yaml

from sim.core import Simulation, SimulationConfig, Position, Velocity
from sim.ecs import World

def load_scenario(path: str) -> Dict[str, Any]:
    p = Path(path)
    with p.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def populate_world_from_scenario(world: World, scenario: Dict[str, Any]) -> None:
    """Populate the given World from scenario dict.

    Expecting scenario format:
      entities:
        - position: {x: 0, y: 0}
          velocity: {vx: 1, vy: 0}

    """
    entities: List[Dict[str, Any]] = scenario.get("entities", []) or []
    for ent in entities:
        eid = world.create_entity()
        pos = ent.get("position")
        vel = ent.get("velocity")
        if pos is not None:
            world.add_component(eid, Position(**pos))
        if vel is not None:
            world.add_component(eid, Velocity(**vel))

def main() -> None:
    parser = argparse.ArgumentParser(description="Run a simple DuskbourneHeir demo scenario")
    parser.add_argument("scenario", type=str, help="Path to scenario YAML")
    parser.add_argument("--checkpoint", type=str, default=None, help="Optional checkpoint path to save after run")
    args = parser.parse_args()

    scenario = load_scenario(args.scenario)
    config_data = scenario.get("config", {})
    if args.checkpoint:
        config_data["checkpoint_path"] = args.checkpoint

    config = SimulationConfig.parse_obj(config_data)
    sim = Simulation(config=config)
    populate_world_from_scenario(sim.world, scenario)

    sim.run()
    # print resulting world state
    print(json.dumps(sim.world.to_dict(), indent=2, sort_keys=True))

if __name__ == "__main__":
    main()