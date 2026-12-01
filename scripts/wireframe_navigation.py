#!/usr/bin/env python3
"""Validate the semantic navigation contract before styling a wireframe."""

import argparse
import json
import sys
from pathlib import Path


def validate(data):
    if not isinstance(data, dict):
        return ["Navigation contract must be a JSON object"]
    errors = []
    if data.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    states = {}
    controls = {}
    transitions = {}
    for item in data.get("states", []):
        key = item.get("id")
        if not key or key in states:
            errors.append(f"Missing or duplicate state ID: {key}")
        states[key] = item
    entry = data.get("entry")
    if entry not in states:
        errors.append(f"Entry state does not exist: {entry}")
    for item in data.get("controls", []):
        key = item.get("id")
        if not key or key in controls:
            errors.append(f"Missing or duplicate control ID: {key}")
        controls[key] = item
        if item.get("on") not in states:
            errors.append(f"Control {key} is on an unknown state: {item.get('on')}")
        for field in ("kind", "label", "action_id"):
            if not item.get(field):
                errors.append(f"Control {key} lacks {field}")
    inbound = {key: 0 for key in states}
    outbound = {key: 0 for key in states}
    used_controls = {key: 0 for key in controls}
    for item in data.get("transitions", []):
        key = item.get("id")
        if not key or key in transitions:
            errors.append(f"Missing or duplicate transition ID: {key}")
        transitions[key] = item
        control = controls.get(item.get("control_id"))
        target = item.get("to")
        if not control:
            errors.append(f"Transition {key} uses an unknown control: {item.get('control_id')}")
        else:
            used_controls[control["id"]] += 1
            if control.get("on") in outbound:
                outbound[control["on"]] += 1
        if target not in states:
            errors.append(f"Transition {key} points to unknown state: {target}")
        else:
            inbound[target] += 1
        if not item.get("guard"):
            errors.append(f"Transition {key} lacks guard; use 'always' for an unconditional action")
    for key, item in controls.items():
        if not used_controls[key] and not item.get("deferred_reason"):
            errors.append(f"Control has no transition or deferred_reason: {key}")
    for key, item in states.items():
        if key != entry and not item.get("scenario_entry") and not inbound[key]:
            errors.append(f"State has no incoming transition or scenario_entry: {key}")
        if not item.get("terminal") and not item.get("deferred_reason") and not outbound[key]:
            errors.append(f"State has no outgoing transition, terminal or deferred_reason: {key}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("navigation_json", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.navigation_json.read_text())
        errors = validate(data)
    except (OSError, ValueError) as exc:
        errors = [str(exc)]
    print(json.dumps({"status": "passed" if not errors else "failed", "errors": errors}, ensure_ascii=False, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
