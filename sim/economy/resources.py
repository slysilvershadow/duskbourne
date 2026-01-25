from __future__ import annotations

from typing import Dict, Optional

from pydantic import BaseModel, Field


class InsufficientResourceError(Exception):
    pass


class CapacityExceededError(Exception):
    pass


class Resource(BaseModel):
    """A single resource entry.

    - id: unique identifier for the resource type (e.g. "wood")
    - name: human readable name
    - type: category (e.g. "raw", "processed")
    - unit: measuring unit (default: "unit")
    - quantity: current amount (must be >= 0)
    """

    id: str
    name: str
    type: str
    unit: str = "unit"
    quantity: float = Field(0.0, ge=0)

    def add(self, amount: float) -> None:
        if amount < 0:
            raise ValueError("amount must be non-negative")
        self.quantity += amount

    def remove(self, amount: float) -> None:
        if amount < 0:
            raise ValueError("amount must be non-negative")
        if amount > self.quantity:
            raise InsufficientResourceError(
                f"Not enough '{self.id}' (requested {amount}, available {self.quantity})"
            )
        self.quantity -= amount


class Inventory(BaseModel):
    """Collection of resources with optional capacity.

    Items are stored in a dict keyed by resource id. Inventory operations are
    deterministic and serializable via pydantic.
    """

    items: Dict[str, Resource] = Field(default_factory=dict)
    capacity: Optional[float] = None  # None means unlimited

    @property
    def total_quantity(self) -> float:
        return sum(r.quantity for r in self.items.values())

    def _check_capacity_for(self, additional: float) -> None:
        if self.capacity is None:
            return
        if self.total_quantity + additional > self.capacity:
            raise CapacityExceededError(
                f"Adding {additional} would exceed capacity ({self.capacity})"
            )

    def add_resource(self, resource: Resource) -> None:
        """Add a resource instance to the inventory (merge by id)."""
        if resource.quantity < 0:
            raise ValueError("resource.quantity must be non-negative")
        self._check_capacity_for(resource.quantity)
        existing = self.items.get(resource.id)
        if existing is None:
            # create a copy to avoid aliasing modifications outside
            self.items[resource.id] = resource.copy()
        else:
            existing.add(resource.quantity)

    def remove_resource(self, resource_id: str, amount: float) -> Resource:
        """Remove amount of resource_id from inventory and return a Resource of removed amount."""
        if amount < 0:
            raise ValueError("amount must be non-negative")
        existing = self.items.get(resource_id)
        if existing is None or existing.quantity < amount:
            raise InsufficientResourceError(
                f"Not enough '{resource_id}' to remove (requested {amount})"
            )
        existing.remove(amount)
        removed = Resource(
            id=existing.id, name=existing.name, type=existing.type, unit=existing.unit, quantity=amount
        )
        if existing.quantity == 0:
            # keep inventory tidy
            del self.items[resource_id]
        return removed

    def get(self, resource_id: str) -> Optional[Resource]:
        r = self.items.get(resource_id)
        return r.copy() if r is not None else None

    def transfer_to(self, dest: "Inventory", resource_id: str, amount: float) -> None:
        """Deterministically transfer amount of resource_id to another inventory."""
        removed = self.remove_resource(resource_id, amount)
        dest.add_resource(removed)


__all__ = ["Resource", "Inventory", "InsufficientResourceError", "CapacityExceededError"]
