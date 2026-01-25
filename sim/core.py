from __future__ import annotations

from dataclasses import dataclass
from typing import Optional
import random

from pydantic import BaseModel

from sim.ecs import Component, System, World, register_component


@register_component
class Position(Component):
    x: float = 0.0
    y: float = 0.0


@register_component
class Velocity(Component):
    vx: float = 0.0
    vy: float = 0.0


class MovementSystem(System):
    """Simple deterministic movement system: position += velocity * dt"""

    def update(self, world: World, dt: float) -> None:
        for eid, (pos, vel) in world.query(Position, Velocity):
            # pydantic models are mutable by default; modify in place
            pos.x += vel.vx * dt
            pos.y += vel.vy * dt


class SimulationConfig(BaseModel):
    seed: Optional[int] = None
    steps: int = 10
    dt: float = 1.0
    checkpoint_path: Optional[str] = None


@dataclass
class Simulation:
    config: SimulationConfig
    world: World = None

    def __post_init__(self) -> None:
        if self.world is None:
            self.world = World()
        if self.config.seed is not None:
            # set deterministic seed for Python's random module
            random.seed(self.config.seed)

    def run(self) -> None:
        # register systems and step the world for the configured number of steps
        # MovementSystem is a default system for Milestone 01 demos
        self.world.register_system(MovementSystem())
        for _ in range(self.config.steps):
            self.world.step(self.config.dt)

        # optionally save checkpoint if configured
        if self.config.checkpoint_path:
            try:
                from sim.state.checkpoint import save_checkpoint
                save_checkpoint(self.world, self.config.checkpoint_path)
            except Exception:
                # do not fail the simulation due to checkpoint issues in the simple demo
                pass


__all__ = ["Position", "Velocity", "MovementSystem", "SimulationConfig", "Simulation"]