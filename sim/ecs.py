from __future__ import annotations

from typing import Any, Dict, Generator, Iterable, List, Optional, Tuple, Type
from pydantic import BaseModel

# Component registry to allow deterministic (de)serialization
COMPONENT_REGISTRY: Dict[str, Type['Component']] = {}

def register_component(cls: Type['Component']) -> Type['Component']:
    """Decorator to register a Component subclass for (de)serialization."""
    COMPONENT_REGISTRY[cls.__name__] = cls
    return cls

class Component(BaseModel):
    """Base class for components. Using pydantic ensures easy serialization."""

class System:
    """Base class for systems. Override update(world, dt) to perform logic."""

    def update(self, world: 'World', dt: float) -> None:  # pragma: no cover - implemented by user systems
        raise NotImplementedError

class World:
    """Lightweight Entity-Component storage and system runner.

    - Entities are integer IDs.
    - Components are pydantic models registered in COMPONENT_REGISTRY.
    - Systems are plain Python objects inheriting from System.
    """

    def __init__(self) -> None:
        self._next_entity: int = 1
        self._components: Dict[int, Dict[str, Component]] = {}
        self._systems: List[System] = []

    def create_entity(self) -> int:
        eid = self._next_entity
        self._next_entity += 1
        self._components[eid] = {}
        return eid

    def destroy_entity(self, entity: int) -> None:
        self._components.pop(entity, None)

    def add_component(self, entity: int, component: Component) -> None:
        if entity not in self._components:
            raise KeyError(f"Entity {entity} does not exist")
        self._components[entity][component.__class__.__name__] = component

    def remove_component(self, entity: int, component_type: Type[Component]) -> None:
        if entity not in self._components:
            return
        self._components[entity].pop(component_type.__name__, None)

    def get_component(self, entity: int, component_type: Type[Component]) -> Optional[Component]:
        return self._components.get(entity, {}).get(component_type.__name__)

    def entities(self) -> Iterable[int]:
        return list(self._components.keys())

    def query(self, *component_types: Type[Component]) -> Generator[Tuple[int, Tuple[Component, ...]], None, None]:
        """Yield (entity, (components...)) for entities that have all requested component types."""
        names = [ct.__name__ for ct in component_types]
        for eid, comps in self._components.items():
            if all(name in comps for name in names):
                yield eid, tuple(comps[name] for name in names)

    def register_system(self, system: System) -> None:
        self._systems.append(system)

    def step(self, dt: float) -> None:
        for system in list(self._systems):
            system.update(self, dt)

    # Serialization support
    def to_dict(self) -> Dict[str, Any]:
        data: Dict[str, Any] = {
            'next_entity': self._next_entity,
            'entities': {},
        }
        for eid, comps in self._components.items():
            data['entities'][str(eid)] = {name: comp.dict() for name, comp in comps.items()}
        return data

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'World':
        w = cls()
        w._next_entity = int(data.get('next_entity', 1))
        entities = data.get('entities', {})
        for eid_str, comps in entities.items():
            eid = int(eid_str)
            w._components[eid] = {}
            for name, comp_data in comps.items():
                comp_cls = COMPONENT_REGISTRY.get(name)
                if comp_cls is None:
                    raise ValueError(f"Unknown component type: {name}; ensure it's registered before loading")
                w._components[eid][name] = comp_cls.parse_obj(comp_data)
        return w

__all__ = ['Component', 'System', 'World', 'register_component', 'COMPONENT_REGISTRY']