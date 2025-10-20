"""
Simulator: takes a Playbook and "runs" it in simulation mode, producing an execution trace.
No network or privileged actions are performed.
"""
from typing import Dict, Any
from .planner import Playbook, Step
import time
from .utils.formatter import pretty_format
from .utils.logger import get_logger

logger = get_logger(__name__)

class Simulator:
    def __init__(self):
        pass

    def run_playbook(self, pb: Playbook) -> Dict[str,Any]:
        trace = {"playbook_id": pb.id, "title": pb.title, "started_at": time.time(), "steps": []}
        for s in pb.steps:
            logger.info("Simulating step %s: %s", s.id, s.description)
            # simulate time
            time.sleep(0.1)
            # produce a deterministic fake result object
            res = {"step_id": s.id, "tool": s.tool, "platform": s.platform, "status":"simulated", "note": f"Simulated execution of {s.tool}"}
            trace["steps"].append(res)
        trace["completed_at"] = time.time()
        return trace
