#!/usr/bin/env python3
"""Validate the core ownership registry without third-party dependencies."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {
    "fleet_job_scheduling": "victorlinux",
    "fleet_job_state": "victorlinux",
    "android_execution_policy": "droidcommand",
    "android_tool_execution": "droidcommand",
    "message_send_consent": "victorsms",
    "file_access_grants": "file-manager",
    "apk_trust_pins": "fleet-manifest",
    "architecture_registry": "fleet-index",
}
RULES = ("standalone_apps", "cloud_opt_in", "device_consent_authoritative",
         "one_active_scheduler_per_fleet")

def validate(data):
    if not isinstance(data, dict) or type(data.get("schema_version")) is not int or data["schema_version"] != 1:
        raise ValueError("unsupported registry schema")
    components = data.get("components")
    if not isinstance(components, dict) or not components:
        raise ValueError("components must be a nonempty object")
    owners = {}
    repos = set()
    for key, item in components.items():
        if not isinstance(item, dict) or not re.fullmatch(r"[a-z][a-z0-9-]*", key):
            raise ValueError("invalid component: " + key)
        repo = item.get("repo")
        if not isinstance(repo, str) or not re.fullmatch(r"Victorious93/[A-Za-z0-9_.-]+", repo):
            raise ValueError("invalid repository: " + key)
        if repo.lower() in repos:
            raise ValueError("duplicate repository: " + repo)
        repos.add(repo.lower())
        roles = item.get("owns")
        if not isinstance(roles, list) or not roles:
            raise ValueError("missing roles: " + key)
        for role in roles:
            if not isinstance(role, str) or not re.fullmatch(r"[a-z][a-z0-9_]*", role):
                raise ValueError("invalid role: " + key)
            if role in owners:
                raise ValueError("duplicate owner for " + role)
            owners[role] = key
    for role, owner in REQUIRED.items():
        if owners.get(role) != owner:
            raise ValueError("incorrect authority for " + role)
    planned = data.get("planned_shared_services")
    if not isinstance(planned, dict):
        raise ValueError("planned services must be an object")
    for role, owner in planned.items():
        if role in owners or not isinstance(owner, str) or owner not in components:
            raise ValueError("invalid planned service: " + role)
    rules = data.get("rules")
    if not isinstance(rules, dict) or any(rules.get(rule) is not True for rule in RULES):
        raise ValueError("mandatory safety rule missing or disabled")
    return len(components), len(owners)

def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key: " + key)
        result[key] = value
    return result

if __name__ == "__main__":
    try:
        data = json.loads((ROOT / "docs/architecture/control-plane.json").read_text(encoding="utf-8"),
                          object_pairs_hook=unique_object)
        components, roles = validate(data)
    except (OSError, ValueError, TypeError) as exc:
        print(f"Invalid control plane: {exc}", file=sys.stderr)
        sys.exit(1)
    print(f"Validated {components} components, {roles} unique responsibilities.")
