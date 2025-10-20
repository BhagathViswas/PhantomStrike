#!/usr/bin/env python3
import argparse, json
from .planner import generate_lateral_movement_playbook
from .simulator import Simulator
from .utils.formatter import pretty_format

def main():
    p = argparse.ArgumentParser(prog="phantomstrike")
    p.add_argument("--hosts", nargs="+", required=True, help="Target hosts for lateral movement plan")
    p.add_argument("--platform", choices=["windows","linux"], default="windows")
    p.add_argument("--out", default="playbook_report.json")
    args = p.parse_args()

    pb = generate_lateral_movement_playbook(args.hosts, platform=args.platform)
    sim = Simulator()
    trace = sim.run_playbook(pb)
    with open(args.out, "w") as fh:
        fh.write(pretty_format(trace))
    print(f"[+] Playbook simulated; report written to {args.out}")

if __name__ == "__main__":
    main()
