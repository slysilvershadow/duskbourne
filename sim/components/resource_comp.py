from __future__ import annotations

from typing import Dict
from pydantic import Field

from sim.ecs import Component, register_component


@register_component
class ResourceHolder(Component):
    """Serializable component that holds simple resources for an entity.

    - inventory: mapping resource_name -> integer amount
    - capacity: maximum total units the holder can store

    Methods are deterministic and intended to be safe for replay and checkpoints
    as required by the DuskbourneHeir documentation.
    """

    inventory: Dict[str, int] = Field(default_factory=dict)
    capacity: int = 100

    # --- convenience accessors ---
    def total(self) -> int:
        """Return total quantity of all resources."""
        return sum(self.inventory.values())

    def available_space(self) -> int:
        """Return remaining capacity."""
        return max(0, int(self.capacity) - self.total())

    # --- mutation helpers (deterministic) ---
    def can_add(self, amount: int) -> bool:
        return amount <= self.available_space()

    def add(self, resource: str, amount: int) -> int:
        """Attempt to add up to `amount` units of `resource`.

        Returns the actual amount added (may be less if capacity limits apply).
        Deterministic: always adds as much as fits.
        """
        if amount <= 0:
            return 0
        can_add = self.available_space()
        add_amt = min(int(amount), can_add)
        if add_amt <= 0:
            return 0
        cur = int(self.inventory.get(resource, 0))
        self.inventory[resource] = cur + add_amt
        return add_amt

    def remove(self, resource: str, amount: int) -> int:
        """Remove up to `amount` units of `resource`.

        Returns the actual amount removed (may be less if not enough resource).
        """
        if amount <= 0:
            return 0
        cur = int(self.inventory.get(resource, 0))
        rem = min(int(amount), cur)
        if rem <= 0:
            return 0
        new = cur - rem
        if new:
            self.inventory[resource] = new
        else:
            # remove key when zero to keep serialization compact
            self.inventory.pop(resource, None)
        return rem

    def peek(self, resource: str) -> int:
        return int(self.inventory.get(resource, 0))

__all__ = ["ResourceHolder"]
