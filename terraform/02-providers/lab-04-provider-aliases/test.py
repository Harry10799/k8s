#!/usr/bin/env python3
"""Acceptance tests for Terraform provider aliases."""
from pathlib import Path
import json
import re
import sys

root = Path(__file__).resolve().parent
source = "\n".join(p.read_text(encoding="utf-8") for p in root.glob("*.tf"))

checks = [
    ("Terraform >= 1.4.0 required", bool(re.search(r'required_version\s*=\s*">=\s*1\.4\.0"', source))),
    ("hashicorp/random provider declared", bool(re.search(r'random\s*=\s*{[^}]*source\s*=\s*"hashicorp/random"', source, re.S))),
    ("Random provider version constrained", bool(re.search(r'random\s*=\s*{[^}]*version\s*=\s*"~>\s*3\.6"', source, re.S))),
    ("Primary provider alias configured", bool(re.search(r'provider\s+"random"\s*{[^}]*alias\s*=\s*"primary"', source, re.S))),
    ("Secondary provider alias configured", bool(re.search(r'provider\s+"random"\s*{[^}]*alias\s*=\s*"secondary"', source, re.S))),
    ("Primary resource uses random.primary", bool(re.search(r'resource\s+"random_pet"\s+"primary"\s*{[^}]*provider\s*=\s*random\.primary', source, re.S))),
    ("Secondary resource uses random.secondary", bool(re.search(r'resource\s+"random_pet"\s+"secondary"\s*{[^}]*provider\s*=\s*random\.secondary', source, re.S))),
    ("Primary resource length is 2", bool(re.search(r'resource\s+"random_pet"\s+"primary"\s*{[^}]*length\s*=\s*2', source, re.S))),
    ("Secondary resource length is 3", bool(re.search(r'resource\s+"random_pet"\s+"secondary"\s*{[^}]*length\s*=\s*3', source, re.S))),
    ("Both resources use hyphen separator", all(re.search(rf'resource\s+"random_pet"\s+"{name}"\s*{{[^}}]*separator\s*=\s*"-"', source, re.S) for name in ("primary", "secondary"))),
    ("Both outputs reference correct IDs", bool(re.search(r'output\s+"primary_name"\s*{[^}]*value\s*=\s*random_pet\.primary\.id', source, re.S)) and bool(re.search(r'output\s+"secondary_name"\s*{[^}]*value\s*=\s*random_pet\.secondary\.id', source, re.S))),
]

plan_path = Path(sys.argv[1]) if len(sys.argv) > 1 else root / ".lab04-plan.json"
if plan_path.exists():
    try:
        plan = json.loads(plan_path.read_text(encoding="utf-8"))
        addresses = {item.get("address") for item in plan.get("resource_changes", [])}
        checks.append(("Plan contains random_pet.primary", "random_pet.primary" in addresses))
        checks.append(("Plan contains random_pet.secondary", "random_pet.secondary" in addresses))
        outputs = plan.get("planned_values", {}).get("outputs", {})
        checks.append(("Plan includes primary_name output", "primary_name" in outputs))
        checks.append(("Plan includes secondary_name output", "secondary_name" in outputs))
    except (OSError, json.JSONDecodeError) as exc:
        checks.append((f"Plan JSON can be parsed ({exc})", False))
else:
    checks.append(("Saved plan JSON exists", False))

failed = 0
for label, ok in checks:
    print(f"[{'PASS' if ok else 'FAIL'}] {label}")
    if not ok:
        failed += 1
        print("       Hint: check the matching TODO in main.tf and the README.")
print(f"\nAssertions: {len(checks) - failed}/{len(checks)} passed")
sys.exit(1 if failed else 0)
