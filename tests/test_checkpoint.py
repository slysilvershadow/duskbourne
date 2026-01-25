from pathlib import Path
import json

from sim.ecs import World
import sim.core
from sim.core import Position, Velocity
from sim.state.checkpoint import save_checkpoint, load_checkpoint

def test_save_and_load_checkpoint(tmp_path):
    w = World()
    eid = w.create_entity()
    w.add_component(eid, Position(x=5.0, y=5.0))
    w.add_component(eid, Velocity(vx=0.0, vy=0.0))

    path = tmp_path / 'state.json'
    save_checkpoint(w, path)

    assert path.exists()

    loaded = load_checkpoint(path)
    pos = loaded.get_component(eid, Position)
    assert pos is not None
    assert pos.x == 5.0
    assert pos.y == 5.0
