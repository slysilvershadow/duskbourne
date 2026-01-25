"""
JSON checkpoint save/load utilities for deterministic replay.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from sim.ecs import World

def save_checkpoint(world: World, path: str | Path) -> None:
    """Save world state to a JSON file."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("w", encoding="utf-8") as f:
        json.dump(world.to_dict(), f, indent=2, sort_keys=True)

def load_checkpoint(path: str | Path) -> World:
    """Load world state from a JSON checkpoint file."""
    p = Path(path)
    with p.open("r", encoding="utf-8") as f:
        data = json.load(f)
    return World.from_dict(data)

__all__ = ["save_checkpoint", "load_checkpoint"]
