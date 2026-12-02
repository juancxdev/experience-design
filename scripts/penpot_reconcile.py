#!/usr/bin/env python3
"""Capture a linked Penpot design and report changes against a saved baseline.

Reads the currently connected file through the local Penpot MCP plugin. It does
not write to Penpot. A comparison reports observations, never approvals.
"""

import argparse
import hashlib
import json
import os
import sys
import urllib.request
from pathlib import Path


def mcp_url():
    override = os.environ.get("PENPOT_MCP_URL")
    if override:
        return override
    project_config = Path.cwd() / "opencode.json"
    if project_config.is_file():
        try:
            config = json.loads(project_config.read_text())
            mcp = config.get("mcp", {})
            configured = mcp.get("penpot", {}).get("url")
            if not configured:
                configured = mcp.get("servers", {}).get("penpot", {}).get("url")
            if configured:
                return configured
        except (OSError, ValueError, AttributeError):
            pass
    return "http://localhost:4401/mcp"


MCP_URL = mcp_url()


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def digest(value):
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def execute(code):
    request = urllib.request.Request(
        MCP_URL,
        json.dumps({
            "jsonrpc": "2.0", "id": 1, "method": "tools/call",
            "params": {"name": "execute_code", "arguments": {"code": code}},
        }).encode(),
        {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"},
    )
    with urllib.request.urlopen(request, timeout=150) as response:
        body = response.read().decode()
    if "data: " not in body:
        raise ValueError("MCP did not return an event-stream result")
    envelope = json.loads(body.split("data: ", 1)[1].split("\n\n", 1)[0])
    if "error" in envelope:
        raise ValueError(envelope["error"])
    content = envelope["result"]["content"]
    if envelope["result"].get("isError"):
        raise ValueError(content)
    payload = json.loads(content[0]["text"])
    if "result" not in payload:
        raise ValueError(payload)
    return payload["result"]


def capture(config):
    file_id = config["file_id"]
    pages = config["pages"]
    code = f"""
const wanted = {canonical(pages)};
const geometry = (s, b) => [s.x-b.x, s.y-b.y, s.width, s.height].map(n => Math.round(n*100)/100);
const result = {{}};
for (const [stage, name] of Object.entries(wanted)) {{
  const page = penpot.currentFile.pages.find(p => p.name === name);
  if (!page) throw Error("Missing page: " + name);
  result[stage] = {{
    page_id: page.id,
    starts: page.flows.map(f => f.startingBoard.getSharedPluginData("nextharness", "element_id")).sort(),
    boards: page.root.children.filter(s => s.type === "board").map(board => ({{
      shape_id: board.id,
      id: board.getSharedPluginData("nextharness", "element_id"),
      name: board.name,
      fill_token: board.tokens.fill ?? null,
      size: [board.width, board.height].map(n => Math.round(n*100)/100),
      elements: board.children.map(shape => ({{
        shape_id: shape.id,
        id: shape.getSharedPluginData("nextharness", "element_id"),
        type: shape.type,
        name: shape.name,
        text: shape.type === "text" ? shape.characters : null,
        component_path: shape.component()?.path ?? null,
        geometry: geometry(shape, board),
        actions: (shape.interactions ?? []).map(i => ({{
          trigger: i.trigger,
          action_type: i.action.type,
          target: i.action.destination?.getSharedPluginData("nextharness", "element_id") ?? null
        }}))
      }})).filter(e => e.id || e.actions.length).sort((a,b) => (a.id ?? a.shape_id).localeCompare(b.id ?? b.shape_id)),
      visuals: board.children.filter(s => !s.getSharedPluginData("nextharness", "element_id") && !(s.interactions?.length)).map(s => ({{
        shape_id: s.id, name: s.name, type: s.type, geometry: geometry(s, board),
        fill: s.fills?.[0]?.fillColor ?? null
      }})).sort((a,b) => a.shape_id.localeCompare(b.shape_id))
    }})).sort((a,b) => (a.id ?? a.shape_id).localeCompare(b.id ?? b.shape_id))
  }};
}}
return {{file_id: penpot.currentFile.id, file_errors: penpot.currentFile.validate().length, stages: result}};
"""
    observed = execute(code)
    if observed["file_id"] != file_id:
        raise ValueError(
            f"Connected file {observed['file_id']} differs from configured {file_id}"
        )
    if observed["file_errors"]:
        raise ValueError(f"Penpot reports {observed['file_errors']} file errors")
    snapshot = {"schema_version": 2, "source": "penpot", **observed}
    snapshot["digest"] = digest(snapshot)
    return snapshot


def keyed(items, label, issues):
    result = {}
    for item in items:
        key = item["id"]
        if not key:
            issues.append({"kind": "missing-semantic-id", "path": label, "shape_id": item["shape_id"]})
            continue
        if key in result:
            issues.append({"kind": "duplicate-semantic-id", "path": label, "id": key})
        result[key] = item
    return result


def compare(before, after):
    for name, snapshot in (("before", before), ("after", after)):
        material = {key: value for key, value in snapshot.items() if key != "digest"}
        if snapshot.get("digest") != digest(material):
            raise ValueError(f"{name} snapshot digest does not match its content")
    if before["file_id"] != after["file_id"]:
        raise ValueError("Cannot compare different Penpot files")
    if before.get("schema_version") != after.get("schema_version"):
        raise ValueError("Cannot compare different snapshot schema versions")
    changes = []
    issues = []
    for stage in sorted(set(before["stages"]) | set(after["stages"])):
        old_stage = before["stages"].get(stage, {"boards": [], "starts": []})
        new_stage = after["stages"].get(stage, {"boards": [], "starts": []})
        if old_stage["starts"] != new_stage["starts"]:
            changes.append({"kind": "flow-start", "stage": stage, "before": old_stage["starts"], "after": new_stage["starts"], "review": "functional"})
        old_boards = keyed(old_stage["boards"], f"{stage}.boards.before", issues)
        new_boards = keyed(new_stage["boards"], f"{stage}.boards.after", issues)
        for board_id in sorted(set(old_boards) | set(new_boards)):
            old = old_boards.get(board_id)
            new = new_boards.get(board_id)
            if old is None or new is None:
                changes.append({"kind": "screen", "stage": stage, "id": board_id, "before": bool(old), "after": bool(new), "review": "functional"})
                continue
            if old["shape_id"] != new["shape_id"]:
                changes.append({"kind": "visual-replacement", "stage": stage, "id": board_id, "review": "visual"})
            if old["fill_token"] != new["fill_token"]:
                changes.append({"kind": "fill-token", "stage": stage, "id": board_id, "before": old["fill_token"], "after": new["fill_token"], "review": "visual"})
            if old.get("size") != new.get("size"):
                changes.append({"kind": "screen-size", "stage": stage, "id": board_id, "before": old.get("size"), "after": new.get("size"), "review": "visual"})
            old_elements = keyed(old["elements"], f"{stage}.{board_id}.before", issues)
            new_elements = keyed(new["elements"], f"{stage}.{board_id}.after", issues)
            for element_id in sorted(set(old_elements) | set(new_elements)):
                prev = old_elements.get(element_id)
                curr = new_elements.get(element_id)
                if prev is None or curr is None:
                    changes.append({"kind": "element", "stage": stage, "screen": board_id, "id": element_id, "before": bool(prev), "after": bool(curr), "review": "inspect"})
                    continue
                for field, kind, review in [
                    ("text", "content", "content"),
                    ("component_path", "component", "semantic"),
                    ("actions", "interaction", "functional"),
                    ("type", "element-type", "semantic"),
                ]:
                    if prev[field] != curr[field]:
                        changes.append({"kind": kind, "stage": stage, "screen": board_id, "id": element_id, "before": prev[field], "after": curr[field], "review": review})
                if prev["shape_id"] != curr["shape_id"]:
                    changes.append({"kind": "visual-replacement", "stage": stage, "screen": board_id, "id": element_id, "review": "visual"})
                if prev.get("geometry") != curr.get("geometry"):
                    changes.append({"kind": "layout", "stage": stage, "screen": board_id, "id": element_id, "before": prev.get("geometry"), "after": curr.get("geometry"), "review": "visual"})
            old_visuals = {v["shape_id"]: v for v in old.get("visuals", [])}
            new_visuals = {v["shape_id"]: v for v in new.get("visuals", [])}
            for shape_id in sorted(set(old_visuals) | set(new_visuals)):
                prev = old_visuals.get(shape_id)
                curr = new_visuals.get(shape_id)
                if prev != curr:
                    changes.append({"kind": "untyped-visual", "stage": stage, "screen": board_id, "shape_id": shape_id, "before": prev, "after": curr, "review": "visual"})
    return {"before_digest": before["digest"], "after_digest": after["digest"],
            "status": "unchanged" if not changes and not issues else "review-required",
            "changes": changes, "issues": issues}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="command", required=True)
    cap = subs.add_parser("capture")
    cap.add_argument("--config", type=Path, required=True)
    cap.add_argument("--output", type=Path, required=True)
    diff = subs.add_parser("compare")
    diff.add_argument("--before", type=Path, required=True)
    diff.add_argument("--after", type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.command == "capture":
            snapshot = capture(json.loads(args.config.read_text()))
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n")
            print(json.dumps({"status": "captured", "file_id": snapshot["file_id"], "digest": snapshot["digest"], "output": str(args.output)}, ensure_ascii=False))
        else:
            before = json.loads(args.before.read_text())
            after = json.loads(args.after.read_text())
            print(json.dumps(compare(before, after), ensure_ascii=False, indent=2))
    except (ValueError, OSError, KeyError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "error", "message": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
