#!/usr/bin/env bash
python -m src.phantomstrike.cli --hosts host1 host2 --platform windows --out demo_playbook.json
cat demo_playbook.json
