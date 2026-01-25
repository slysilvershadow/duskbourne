import json
from sim.ecs import World

import sim.core  # ensure components are registered

def test_world_serialization_roundtrip(tmp_path):
    w = World()
    eid = w.create_entity()
    # add components from sim.core
    from sim.core import Position, Velocity

    w.add_component(eid, Position(x=1.5, y=-2.0))
    w.add_component(eid, Velocity(vx=0.25, vy=0.75))

    data = w.to_dict()
    assert 'entities' in data
    s = json.dumps(data)

    # load back
    new_w = World.from_dict(json.loads(s))
    pos = new_w.get_component(eid, Position)
    vel = new_w.get_component(eid, Velocity)

    assert pos is not None
    assert vel is not None
    assert pos.x == 1.5
    assert pos.y == -2.0
    assert vel.vx == 0.25
    assert vel.vy == 0.75
