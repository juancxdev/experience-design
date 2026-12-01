#!/usr/bin/env python3
"""Check a Penpot prototype's canonical entry and primary navigation links."""

import argparse
import json
import sys
from pathlib import Path

from penpot_reconcile import execute


def inspect(config):
    prototype = config["prototype"]
    code = """
const pageId = __PAGE_ID__;
const page = penpot.currentFile.pages.find(p => p.id === pageId);
if (!page) throw Error("Prototype page not found: " + pageId);
const sem = s => s.getSharedPluginData("nextharness", "element_id");
const children = page.root.children.filter(s => s.type === "board");
const visit = s => (s.children ?? []).flatMap(c => [c, ...visit(c)]);
return {
  file_id: penpot.currentFile.id,
  page_id: page.id,
  viewer_first: children.at(-1) ? {id: children.at(-1).id, semantic_id: sem(children.at(-1))} : null,
  flows: page.flows.map(f => ({name: f.name, board_id: f.startingBoard?.id})),
  boards: children.map(b => ({
    id: b.id, semantic_id: sem(b), board_interactions: (b.interactions ?? []).length,
    links: visit(b).flatMap(s => (s.interactions ?? []).map(i => ({
      control_id: sem(s), target: sem(i.action.destination), trigger: i.trigger,
      action: i.action.type
    })))
  }))
};
""".replace("__PAGE_ID__", json.dumps(prototype["page_id"]))
    return execute(code)


def check(config, observed):
    expected = config["prototype"]
    errors = []
    if observed["file_id"] != config["file_id"]:
        errors.append("Connected file_id differs from the linked file")
    if observed["page_id"] != expected["page_id"]:
        errors.append("Prototype page_id differs")
    first = observed["viewer_first"]
    if first is None or first["id"] != expected["board_id"] or first["semantic_id"] != expected["entry_screen_id"]:
        errors.append("View mode default board is not the canonical entry")
    flows = [f for f in observed["flows"] if f["name"] == expected["flow_name"]]
    if len(flows) != 1 or flows[0]["board_id"] != expected["board_id"]:
        errors.append("Primary flow does not start at the canonical entry")
    boards = {b["semantic_id"]: b for b in observed["boards"]}
    if len(boards) != len(observed["boards"]):
        errors.append("Duplicate semantic board ID")
    for board in observed["boards"]:
        if board["board_interactions"]:
            errors.append(f"Screen board has interactions: {board['semantic_id']}")
    for step in expected.get("primary_path", []):
        board = boards.get(step["from"])
        if not board:
            errors.append(f"Missing source board: {step['from']}")
            continue
        matches = [link for link in board["links"] if link["control_id"] == step["control_id"] and link["target"] == step["to"] and link["trigger"] == "click" and link["action"] == "navigate-to"]
        if len(matches) != 1:
            errors.append(f"Expected exactly one click link: {step['from']} / {step['control_id']} → {step['to']}; found {len(matches)}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, type=Path)
    args = parser.parse_args()
    config = json.loads(args.config.read_text())
    try:
        observed = inspect(config)
        errors = check(config, observed)
    except Exception as exc:
        print(json.dumps({"status": "error", "error": str(exc)}, ensure_ascii=False))
        return 2
    print(json.dumps({"status": "passed" if not errors else "failed", "viewer_first": observed["viewer_first"], "checked_steps": len(config["prototype"].get("primary_path", [])), "errors": errors}, ensure_ascii=False, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
