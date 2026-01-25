from __future__ import annotations

from typing import List, Optional

from sim.ecs import System, World
from sim.events import Event, EventBus


class Scheduler(System):
    """Tick-based scheduler system.

    Responsibilities:
    - Ensure a deterministic EventBus is attached to the World (world.event_bus)
    - Maintain a monotonic integer tick counter on the World (world.current_tick)
    - Provide schedule_in and schedule_at helpers to emit events to the EventBus
    - On each update, increment the world's current_tick and move ready events for that
      tick into world.recent_events so other systems can consume them deterministically
      during the same step.

    Notes:
    - This design avoids modifying sim/ecs.py directly: the Scheduler lazily attaches
      the EventBus and current_tick attributes to the World instance when first used.
    - Event ordering is deterministic because EventBus assigns monotonic seq ids.
    """

    def __init__(self) -> None:
        # nothing stored here aside from optional bookkeeping
        super().__init__()

    # --- scheduling helpers ---
    def _ensure_bus(self, world: World) -> EventBus:
        bus = getattr(world, "event_bus", None)
        if bus is None:
            bus = EventBus()
            setattr(world, "event_bus", bus)
        return bus

    def _ensure_tick(self, world: World) -> int:
        if not hasattr(world, "current_tick"):
            setattr(world, "current_tick", 0)
        return int(getattr(world, "current_tick"))

    def schedule_in(self, world: World, delay: int, event: Event) -> Event:
        """Schedule an event delay ticks from the current world tick (delay >= 0)."""
        if delay < 0:
            raise ValueError("delay must be >= 0")
        current = self._ensure_tick(world)
        event.tick = current + int(delay)
        bus = self._ensure_bus(world)
        return bus.emit(event)

    def schedule_at(self, world: World, tick: int, event: Event) -> Event:
        """Schedule an event at an absolute tick value."""
        if tick < 0:
            raise ValueError("tick must be >= 0")
        event.tick = int(tick)
        bus = self._ensure_bus(world)
        return bus.emit(event)

    def cancel(self, world: World, seq: int) -> bool:
        bus = self._ensure_bus(world)
        return bus.cancel(int(seq))

    def get_current_tick(self, world: World) -> int:
        return int(getattr(world, "current_tick", 0))

    # --- System.update: advance tick and collect ready events ---
    def update(self, world: World, dt: float) -> None:
        # increment the world's tick counter (each step is one tick)
        current = self._ensure_tick(world)
        current += 1
        setattr(world, "current_tick", current)

        # ensure event_bus exists so external callers can rely on it
        bus = self._ensure_bus(world)

        # drain ready events for this tick and expose them to the world
        ready = bus.drain_up_to_tick(current)
        # store recent events in deterministic order on the world for other systems
        setattr(world, "recent_events", ready)

    # convenience serialization helpers (delegate to the world event bus if present)
    def to_dict(self, world: World) -> dict:
        bus = getattr(world, "event_bus", None)
        return {
            "current_tick": int(getattr(world, "current_tick", 0)),
            "event_bus": bus.to_dict() if bus is not None else None,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Scheduler":
        # construct a scheduler instance; to fully restore state the caller should
        # attach event_bus/from_dict to the world using this payload.
        s = cls()
        return s


__all__ = ["Scheduler"]
