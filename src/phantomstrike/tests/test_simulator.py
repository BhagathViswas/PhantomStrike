from phantomstrike.planner import generate_lateral_movement_playbook
from phantomstrike.simulator import Simulator
def test_simulator_run():
    pb = generate_lateral_movement_playbook(["host1"], platform="windows")
    sim = Simulator()
    trace = sim.run_playbook(pb)
    assert "steps" in trace and len(trace["steps"]) == len(pb.steps)
