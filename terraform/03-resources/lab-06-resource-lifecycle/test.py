#!/usr/bin/env python3
"""Acceptance tests for Terraform resource lifecycle basics."""
from pathlib import Path
import json
import re
import sys

root = Path(__file__).resolve().parent
source = "\n".join(p.read_text(encoding="utf-8") for p in root.glob("*.tf"))

resource_match = re.search(
    r'resource\s+"terraform_data"\s+"demo"\s*{(.*?)}',
    source,
    re.S,
)
resource = resource_match.group(1) if resource_match else ""

id_match = re.search(r'output\s+"resource_id"\s*{([^}]+)}', source, re.S)
input_match = re.search(r'output\s+"resource_input"\s*{([^}]+)}', source, re.S)
id_output = id_match.group(1) if id_match else ""
input_output = input_match.group(1) if input_match else ""

checks = [
    ("Terraform >= 1.4.0 required", bool(re.search(r'required_version\s*=\s*">=\s*1\.4\.0"', source))),
    ("terraform_data.demo resource declared", bool(resource)),
    ("Resource input contains app catalog", bool(re.search(r'app\s*=\s*"catalog"', resource))),
    ("Resource input contains version 1.0", bool(re.search(r'version\s*=\s*"1\.0"', resource))),
    ("triggers_replace is release-1", bool(re.search(r'triggers_replace\s*=\s*\[\s*"release-1"\s*\]', resource))),
    ("resource_id output references resource ID", bool(re.search(r'value\s*=\s*terraform_data\.demo\.id', id_output))),
    ("resource_input output references resource output", bool(re.search(r'value\s*=\s*terraform_data\.demo\.output', input_output))),
]

plan_path = Path(sys.argv[1]) if len(sys.argv) > 1 else root / ".lab06-plan.json"
if plan_path.exists():
    try:
        plan = json.loads(plan_path.read_text(encoding="utf-8"))
        changes = plan.get("resource_changes", [])
        demo = next((item for item in changes if item.get("address") == "terraform_data.demo"), None)
        checks.append(("Plan contains terraform_data.demo", demo is not None))
        if demo:
            checks.append(("Baseline plan proposes resource creation", demo.get("change", {}).get("actions") == ["create"]))
        outputs = plan.get("planned_values", {}).get("outputs", {})
        checks.append(("Plan includes resource_id output", "resource_id" in outputs))
        checks.append(("Plan includes resource_input output", "resource_input" in outputs))
    except (OSError, json.JSONDecodeError) as exc:
        checks.append((f"Plan JSON can be parsed ({exc})", False))
else:
    checks.append(("Saved plan JSON exists", False))

failed = 0
for label, ok in checks:
    print(f"[{'PASS' if ok else 'FAIL'}] {label}")
    if not ok:
        failed += 1
        print("       Hint: check the matching TODO in main.tf or rerun terraform plan.")
print(f"\nAssertions: {len(checks) - failed}/{len(checks)} passed")
sys.exit(1 if failed else 0)
