#!/usr/bin/env python3
"""Acceptance tests for Lab 03 provider configuration and saved plan."""
from pathlib import Path
import json
import re
import sys

root = Path(__file__).resolve().parent
source = "\n".join(p.read_text(encoding="utf-8") for p in root.glob("*.tf"))

checks = [
    ("Terraform >= 1.4.0 required", bool(re.search(r'required_version\s*=\s*">=\s*1\.4\.0"', source))),
    ("Random provider declared", bool(re.search(r'random\s*=\s*{[^}]*source\s*=\s*"hashicorp/random"', source, re.S))),
    ("Random provider version constrained to ~> 3.6", bool(re.search(r'random\s*=\s*{[^}]*version\s*=\s*"~>\s*3\.6"', source, re.S))),
    ("Random provider configured", bool(re.search(r'provider\s+"random"\s*{\s*}', source))),
    ("random_pet.demo declared", bool(re.search(r'resource\s+"random_pet"\s+"demo"\s*{', source))),
    ("random_pet length is 2", bool(re.search(r'resource\s+"random_pet"\s+"demo"\s*{[^}]*length\s*=\s*2', source, re.S))),
    ("random_pet separator is hyphen", bool(re.search(r'resource\s+"random_pet"\s+"demo"\s*{[^}]*separator\s*=\s*"-"', source, re.S))),
    ("generated_name output references resource id", bool(re.search(r'output\s+"generated_name"\s*{[^}]*value\s*=\s*random_pet\.demo\.id', source, re.S))),
]

plan_path = Path(sys.argv[1]) if len(sys.argv) > 1 else root / ".lab03-plan.json"
if plan_path.exists():
    try:
        plan = json.loads(plan_path.read_text(encoding="utf-8"))
        changes = plan.get("resource_changes", [])
        resource = next((r for r in changes if r.get("address") == "random_pet.demo"), None)
        checks.append(("Saved plan includes random_pet.demo", resource is not None))
        if resource:
            actions = resource.get("change", {}).get("actions", [])
            checks.append(("Plan contains a recognized resource action", any(a in actions for a in ("create", "update", "no-op", "delete"))))
        outputs = plan.get("planned_values", {}).get("outputs", {})
        checks.append(("Plan includes generated_name output", "generated_name" in outputs))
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
print(f"\nAssertions: {len(checks) - failed}/{len(checks)} passed")
sys.exit(1 if failed else 0)
