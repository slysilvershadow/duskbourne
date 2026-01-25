import json
from pathlib import Path
import tempfile

from sim.ecs import World
import sim.core
from sim.core import Position, Velocity, MovementSystem, Simulation, SimulationConfig
from sim.state.checkpoint import load_checkpoint

def test_movement_system_simple():
    w = World()
    eid = w.create_entity()
    w.add_component(eid, Position(x=0.0, y=0.0))
    w.add_component(eid, Velocity(vx=2.0, vy=0.5))

    # register and run movement system manually
    w.register_system(MovementSystem())
    w.step(0.5)

    pos = w.get_component(eid, Position)
    assert pos is not None
    assert pos.x == 1.0  # 2.0 * 0.5
    assert pos.y == 0.25  # 0.5 * 0.5

def test_simulation_runs_and_writes_checkpoint(tmp_path):
    cfg = SimulationConfig(seed=123, steps=2, dt=1.0, checkpoint_path=str(tmp_path / 'chk.json'))
    sim = Simulation(config=cfg)

    # populate world
    eid = sim.world.create_entity()
    sim.world.add_component(eid, Position(x=0.0, y=0.0))
    sim.world.add_component(eid, Velocity(vx=1.0, vy=0.0))

    sim.run()

    # after 2 steps with dt=1.0 and vx=1.0, x should have advanced by 2
    pos = sim.world.get_component(eid, Position)
    assert pos.x == 2.0

    # checkpoint should exist and be loadable
    chk = tmp_path / 'chk.json'
    assert chk.exists()

    loaded = load_checkpoint(chk)
    loaded_pos = loaded.get_component(eid, Position)
    assert loaded_pos is not None
    assert loaded_pos.x == 2.0
