#!/usr/bin/env python3
"""Install experience-design in one OpenCode project; never edit user config."""

import argparse
import json
import shutil
import sys
from pathlib import Path
from typing import Optional
from urllib.parse import urlparse


FILES = (
    "SKILL.md",
    "README.md",
    "OPERATING-MODEL.md",
    "INSTALACION.md",
    "GUIA-TALLER.md",
    "references/penpot-resources.md",
    "references/penpot-manual-setup.md",
    "references/flow-and-continuity.md",
    "references/resume-penpot.md",
    "references/prototype-verification.md",
    "references/layout-quality.md",
    "references/wireframe-navigation.md",
    "references/navigation.example.json",
    "scripts/penpot_reconcile.py",
    "scripts/prototype_check.py",
    "scripts/wireframe_navigation.py",
)


def plan(project: Path, url: Optional[str] = None, update: bool = False):
    if not project.is_dir():
        raise ValueError(f"Project directory does not exist: {project}")
    if url:
        parsed = urlparse(url)
        if parsed.scheme not in ("http", "https") or not parsed.netloc:
            raise ValueError("--mcp-url must be an absolute http(s) URL")
        if parsed.username or parsed.password or parsed.query or parsed.fragment:
            raise ValueError("Do not put credentials, query strings or fragments in --mcp-url")
    source = Path(__file__).resolve().parent.parent
    target = project / ".opencode" / "skills" / "experience-design"
    config_path = project / "opencode.json"
    if url and (project / "opencode.jsonc").exists() and not config_path.exists():
        raise ValueError("Project uses opencode.jsonc; add mcp.penpot manually or use a JSON opencode.json, then rerun the installer")
    config = None
    if url and config_path.exists():
        try:
            config = json.loads(config_path.read_text())
        except (OSError, json.JSONDecodeError) as exc:
            raise ValueError(
                f"Cannot safely merge {config_path}; use a JSON opencode.json or add mcp.penpot manually"
            ) from exc
        if not isinstance(config, dict):
            raise ValueError("opencode.json root must be an object")
    if url:
        if config is None:
            config = {}
        mcp = config.get("mcp", {})
        if not isinstance(mcp, dict):
            raise ValueError("opencode.json mcp must be an object")
        legacy_servers = mcp.get("servers")
        if legacy_servers is not None and not isinstance(legacy_servers, dict):
            raise ValueError("opencode.json mcp.servers must be an object when present")
        existing = mcp.get("penpot")
        if existing is None and isinstance(legacy_servers, dict):
            existing = legacy_servers.get("penpot")
        desired = {"type": "remote", "url": url}
        if existing is not None and existing != desired:
            raise ValueError("A different mcp.penpot already exists; resolve it manually")
    for relative in FILES:
        if not (source / relative).is_file():
            raise ValueError(f"Missing package file: {relative}")
        dest = target / relative
        if dest.exists() and dest.read_bytes() != (source / relative).read_bytes() and not update:
            raise ValueError(f"Existing skill file differs: {dest}; update manually")
    if url:
        config.setdefault("$schema", "https://opencode.ai/config.json")
        mcp = config.setdefault("mcp", {})
        # OpenCode 2.1.x reads servers directly under `mcp`. Older examples
        # used `mcp.servers`; migrate that legacy container while preserving
        # other configured servers.
        legacy_servers = mcp.pop("servers", None)
        if isinstance(legacy_servers, dict):
            for name, server in legacy_servers.items():
                mcp.setdefault(name, server)
        mcp["penpot"] = desired
    return source, target, config_path, config


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", default=Path.cwd(), type=Path)
    parser.add_argument("--mcp-url", help="Optional project MCP URL; omit to install only the skill")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--update", action="store_true", help="Update files from this package in an existing project skill")
    args = parser.parse_args()
    try:
        source, target, config_path, config = plan(args.project.resolve(), args.mcp_url, args.update)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"Skill: {target}")
    if config is not None:
        print(f"MCP config: {config_path} → penpot = {args.mcp_url}")
    else:
        print("MCP config: unchanged; configure Penpot when its URL is known")
    if args.dry_run:
        return 0
    for relative in FILES:
        destination = target / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source / relative, destination)
    if config is not None:
        config_path.write_text(json.dumps(config, ensure_ascii=False, indent=2) + "\n")
    print("Installed. OpenCode: load @experience-design")
    return 0


if __name__ == "__main__":
    sys.exit(main())
