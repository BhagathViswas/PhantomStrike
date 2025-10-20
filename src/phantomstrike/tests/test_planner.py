from phantomstrike.planner import generate_lateral_movement_playbook
def test_generate_playbook():
    pb = generate_lateral_movement_playbook(["host1","host2"], platform="linux")
    assert pb.title
    assert len(pb.steps) >= 3
