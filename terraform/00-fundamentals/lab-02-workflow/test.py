#!/usr/bin/env python3
"""Acceptance tests for Lab 02. Checks configuration and the saved plan."""
from pathlib import Path
import json
import re
import sys

root = Path(__file__).resolve().parent
source = "\n".join(p.read_text(encoding="utf-8") for p in root.glob("*.tf"))
checks = [
    ("Terraform >= 1.4.0 required", bool(re.search(r'required_version\s*=\s*">=\s*1\.4\.0"', source))),
    ("terraform_data.workflow declared", bool(re.search(r'resource\s+"terraform_data"\s+"workflow"\s*{', source))),
    ("Requested input value configured", bool(re.search(r'input\s*=\s*"workflow-lab-v1"', source))),
    ("workflow_value output declared", bool(re.search(r'output\s+"workflow_value"\s*{', source))),
    ("Output references resource output", "terraform_data.workflow.output" in source),
]
plan_path = Path(sys.argv[1]) if len(sys.argv) > 1 else root / ".lab02-plan.json"
if plan_path.exists():
    try:
        plan = json.loads(plan_path.read_text(encoding="utf-8"))
        changes = plan.get("resource_changes", [])
        resource = next((r for r in changes if r.get("address") == "terraform_data.workflow"), None)
        checks.append(("Saved plan includes terraform_data.workflow", resource is not None))
        if resource:
            actions = resource.get("change", {}).get("actions", [])
            checks.append(("Plan contains a recognized resource action", any(a in actions for a in ("create", "update", "no-op", "delete"))))
            after = resource.get("change", {}).get("after") or {}
            checks.append(("Plan contains requested input", after.get("input") == "workflow-lab-v1"))
        outputs = plan.get("planned_values", {}).get("outputs", {})
        checks.append(("Plan includes workflow_value output", "workflow_value" in outputs))
    except (json.JSONDecodeError, OSError) as exc:
        checks.append((f"Saved plan JSON readable ({exc})", False))
else:
    checks.append(("Saved plan JSON exists", False))

failed = 0
for label, ok in checks:
    print(f"[{'PASS' if ok else 'FAIL'}] {label}")
    if not ok:
        failed += 1
        print("       Hint: compare main.tf with the requirements in README.md.")
print(f"\nAssertions: {len(checks)-failed}/{len(checks)} passed")
sys.exit(1 if failed else 0)
