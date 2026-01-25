"""from __future__ import annotations

from typing import Any, Dict, List, Optional
from pydantic import BaseModel

# DuskbourneHeir: deterministic, serializable event primitives
# Event objects are plain pydantic models; EventBus assigns a deterministic
# sequence id on emit and supports serialization for checkpoints.

class Event(BaseModel):
    """Base event model.

    Fields:
      - name: string identifier of the event type
      - tick: simulation tick (integer) when the event should be considered
      - seq: deterministic sequence id assigned by EventBus on emit
      - payload: arbitrary JSON-serializable payload
    """

    name: str
    tick: int = 0
    seq: Optional[int] = None
    payload: Dict[str, Any] = {}

    class Config:
        arbitrary_types_allowed = True
        extra = 'allow'


def scheduled_event(name: str, tick: int, payload: Optional[Dict[str, Any]] = None) -> Event:
    """Convenience constructor for a scheduled event."""
    return Event(name=name, tick=int(tick), payload=payload or {})


class EventBus:
    """Deterministic, append-only event queue.

    - Emits assign monotonically increasing sequence ids.
    - Ordering is by sequence id (stable deterministic order).
    - Supports drain semantics and serialization for checkpoints.
    """

    def __init__(self, next_seq: int = 1) -> None:
        self._queue: List[Event] = []
        self._next_seq: int = int(next_seq)

    # --- emission API ---
    def emit(self, event: Event) -> Event:
        """Emit an event to the bus. The bus will assign a sequence id if missing.

        Returns the event (mutable - seq may be set).
        """
        if event.seq is None:
            event.seq = self._next_seq
            self._next_seq += 1
        # append preserves emit order; sequence id is primary ordering key
        self._queue.append(event)
        return event

    # --- consumption API ---
    def peek(self) -> Optional[Event]:
        """Return the first queued event (by seq) or None if empty."""
        if not self._queue:
            return None
        # queue is append-ordered and seq monotonic, so first element has smallest seq
        return min(self._queue, key=lambda e: e.seq)

    def pop_all(self) -> List[Event]:
        """Return all queued events in deterministic order and clear the queue."""
        out = sorted(self._queue, key=lambda e: e.seq)
        self._queue = []
        return out

    def drain_up_to_tick(self, tick: int) -> List[Event]:
        """Return and remove all events whose tick <= given tick, ordered by seq."""
        ready = [e for e in self._queue if e.tick <= int(tick)]
        ready.sort(key=lambda e: e.seq)
        # keep only events scheduled for later
        self._queue = [e for e in self._queue if e.tick > int(tick)]
        return ready

    def cancel(self, seq: int) -> bool:
        """Remove an event by sequence id. Returns True if removed."""
        for i, e in enumerate(self._queue):
            if e.seq == seq:
                del self._queue[i]
                return True
        return False

    def clear(self) -> None:
        self._queue = []

    # --- serialization for checkpoints ---
    def to_dict(self) -> Dict[str, Any]:
        return {
            'next_seq': self._next_seq,
            'events': [e.dict() for e in self._queue],
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'EventBus':
        bus = cls(next_seq=int(data.get('next_seq', 1)))
        events = data.get('events', []) or []
        for ev in events:
            # pydantic will coerce types
            e = Event.parse_obj(ev)
            bus._queue.append(e)
        return bus


__all__ = ["Event", "EventBus", "scheduled_event"]
"""