from typing import List, Dict, Any
from pydantic import BaseModel
from dataclasses import dataclass
import uuid
from .utils.formatter import pretty_format

@dataclass
class Step:
    id: str
    description: str
    tool: str
    platform: str
    details: Dict[str,Any]

@dataclass
class Playbook:
    id: str
    title: str
    description: str
    steps: List[Step]

def generate_lateral_movement_playbook(hosts: List[str], platform: str = "windows") -> Playbook:
    """
    Generate a safe playbook describing lateral movement plan.
    This playbook is textual and does not execute any actions.
    """
    title = f"Lateral movement plan for {','.join(hosts)}"
    steps = []
    # staged: credential discovery -> pivot -> access checks -> cleanup
    steps.append(Step(id=str(uuid.uuid4()), description="Credential discovery (simulate cached creds and LSA dump)", tool="enum-cred", platform=platform, details={"notes":"Simulated artifacts only"}))
    for h in hosts:
        steps.append(Step(id=str(uuid.uuid4()), description=f"Attempt lateral access to {h} (simulated)", tool="ps-remotex", platform=platform, details={"target":h}))
        steps.append(Step(id=str(uuid.uuid4()), description=f"Check for admin shares on {h}", tool="smb-check", platform=platform, details={"target":h}))
    steps.append(Step(id=str(uuid.uuid4()), description="Post-access pivot planning notes", tool="doc", platform=platform, details={}))
    pb = Playbook(id=str(uuid.uuid4()), title=title, description="Auto-generated lateral movement playbook (simulation)", steps=steps)
    return pb
