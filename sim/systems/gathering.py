from __future__ import annotations

from typing import Dict, Any, Optional

from pydantic import Field

from sim.ecs import Component, System, World, register_component
from sim.components.resource_comp import ResourceHolder
from sim.events import Event, EventBus, scheduled_event


@register_component
class ResourceNode(Component):
    """Serializable resource node component holding a finite resource pool.

    Fields:
      - resource: name of the resource (e.g., 'wood')
      - amount: integer remaining units at this node
      - gather_amount: default units taken per gather action
    """

    resource: str = "resource"
    amount: int = 0
    gather_amount: int = 1


class GatheringSystem(System):
    """System that processes 'gather' events and moves resources from nodes
    to entity ResourceHolder components in a deterministic, serializable way.

    Expected event format (Event.payload):
      {
        'entity': <entity_id:int>,
        'node': <node_entity_id:int>,
        'amount': <optional:int>  # desired amount to gather; defaults to node.gather_amount
      }

    The system listens on world.recent_events (populated by the Scheduler) and
    emits a 'gather_result' event describing the outcome.
    """

    def __init__(self) -> None:
        super().__init__()

    # --- helper for scheduling a gather action ---
    @staticmethod
    def schedule_gather(world: World, delay: int, entity: int, node: int, amount: Optional[int] = None) -> Event:
        """Schedule a gather event to occur delay ticks in the future.

        Returns the scheduled Event (with assigned seq).
        """
        # ensure an EventBus exists on the world (Scheduler typically attaches it)
        bus = getattr(world, "event_bus", None)
        if bus is None:
            bus = EventBus()
            setattr(world, "event_bus", bus)
        current = int(getattr(world, "current_tick", 0))
        payload: Dict[str, Any] = {"entity": int(entity), "node": int(node)}
        if amount is not None:
            payload["amount"] = int(amount)
        ev = Event(name="gather", tick=current + int(delay), payload=payload)
        return bus.emit(ev)

    def update(self, world: World, dt: float) -> None:
        # read recent events prepared by Scheduler
        recent = getattr(world, "recent_events", []) or []
        bus = getattr(world, "event_bus", None)
        if bus is None:
            # nothing to do if no event bus is present
            return

        results = []
        for ev in list(recent):
            if ev.name != "gather":
                continue
            payload = ev.payload or {}
            ent = int(payload.get("entity", -1))
            node_eid = int(payload.get("node", -1))
            desired = payload.get("amount")

            # gather result container
            result_payload: Dict[str, Any] = {
                "entity": ent,
                "node": node_eid,
                "tick": int(getattr(world, "current_tick", 0)),
                "requested": None,
                "taken": 0,
                "reason": ""
            }

            # validate existence of components
            node_comp: Optional[ResourceNode] = world.get_component(node_eid, ResourceNode)  # type: ignore[arg-type]
            holder: Optional[ResourceHolder] = world.get_component(ent, ResourceHolder)  # type: ignore[arg-type]

            if node_comp is None:
                result_payload["reason"] = "no_node"
                results.append((ev, result_payload))
                continue

            if holder is None:
                result_payload["reason"] = "no_holder"
                results.append((ev, result_payload))
                continue

            # determine amount to attempt
            if desired is None:
                desired_amt = int(node_comp.gather_amount)
            else:
                desired_amt = int(desired)
            desired_amt = max(0, desired_amt)
            result_payload["requested"] = desired_amt

            if desired_amt == 0:
                result_payload["reason"] = "zero_requested"
                results.append((ev, result_payload))
                continue

            # determine available on node and capacity in holder
            available_on_node = int(max(0, node_comp.amount))
            can_accept = int(holder.available_space())

            taken = min(desired_amt, available_on_node, can_accept)

            if taken <= 0:
                # could be because node empty or holder full
                if available_on_node <= 0:
                    result_payload["reason"] = "node_empty"
                else:
                    result_payload["reason"] = "holder_full"
                result_payload["taken"] = 0
                results.append((ev, result_payload))
                continue

            # apply deterministic mutations
            node_comp.amount = available_on_node - taken
            added = holder.add(node_comp.resource, taken)
            # added should equal taken in our deterministic flow, but record actual
            result_payload["taken"] = int(added)
            if added != taken:
                result_payload["reason"] = "partial_added"
            else:
                result_payload["reason"] = "ok"

            results.append((ev, result_payload))

        # emit result events for all processed gathers in the same tick (deterministic order)
        # order by original event.seq to preserve causal ordering
        results.sort(key=lambda r: r[0].seq if r[0].seq is not None else 0)
        for orig_ev, payload in results:
            res_ev = Event(name="gather_result", tick=int(getattr(world, "current_tick", 0)), payload=payload)
            bus.emit(res_ev)


__all__ = ["ResourceNode", "GatheringSystem"]