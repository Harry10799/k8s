#!/usr/bin/env python3
"""Acceptance tests for Terraform resource basics."""
from pathlib import Path
import json
import re
import sys

root = Path(__file__).resolve().parent
source = "\n".join(p.read_text(encoding="utf-8") for p in root.glob("*.tf"))

def block(kind, type_name, local_name):
    pattern = rf'{kind}\s+"{type_name}"\s+"{local_name}"\s*{{([^{{}}]*)}}'
    match = re.search(pattern, source, re.S)
    return match.group(1) if match else ""

pet = block("resource", "random_pet", "app_name")
suffix = block("resource", "random_string", "suffix")
app_output = re.search(r'output\\s+"app_name"\\s*{([^}]+)}', source, re.S)
suffix_output = re.search(r'output\\s+"app_suffix"\\s*{([^}]+)}', source, re.S)
summary_output = re.search(r'output\\s+"resource_summary"\\s*{(.*?)(?=\\noutput\\s+"|\\Z)', source, re.S)
app_output = app_output.group(1) if app_output else ""
suffix_output = suffix_output.group(1) if suffix_output else ""
summary_output = summary_output.group(1) if summary_output else ""

checks = [
    ("Terraform >= 1.4.0 required", bool(re.search(r'required_version\s*=\s*">=\s*1\.4\.0"', source))),
    ("hashicorp/random provider declared", bool(re.search(r'random\s*=\s*{[^}]*source\s*=\s*"hashicorp/random"', source, re.S))),
    ("Random provider version constrained", bool(re.search(r'random\s*=\s*{[^}]*version\s*=\s*"~>\s*3\.6"', source, re.S))),
    ("Random provider configured", bool(re.search(r'provider\s+"random"\s*{\s*}', source))),
    ("random_pet.app_name resource declared", bool(pet)),
    ("random_pet length is 2", bool(re.search(r'length\s*=\s*2\b', pet))),
    ("random_pet separator is hyphen", bool(re.search(r'separator\s*=\s*"-"', pet))),
    ("random_string.suffix resource declared", bool(suffix)),
    ("random_string length is 4", bool(re.search(r'length\s*=\s*4\b', suffix))),
    ("random_string special disabled", bool(re.search(r'special\s*=\s*false', suffix))),
    ("random_string uppercase disabled", bool(re.search(r'upper\s*=\s*false', suffix))),
    ("random_string lowercase enabled", bool(re.search(r'lower\s*=\s*true', suffix))),
    ("random_string numeric enabled", bool(re.search(r'numeric\s*=\s*true', suffix))),
    ("app_name output references resource ID", bool(re.search(r'value\s*=\s*random_pet\.app_name\.id', app_output))),
    ("app_suffix output references resource result", bool(re.search(r'value\s*=\s*random_string\.suffix\.result', suffix_output))),
    ("resource_summary output references both resources", "random_pet.app_name.id" in summary_output and "random_string.suffix.result" in summary_output),
]

plan_path = Path(sys.argv[1]) if len(sys.argv) > 1 else root / ".lab05-plan.json"
if plan_path.exists():
    try:
        plan = json.loads(plan_path.read_text(encoding="utf-8"))
        addresses = {item.get("address") for item in plan.get("resource_changes", [])}
        checks.append(("Plan contains random_pet.app_name", "random_pet.app_name" in addresses))
        checks.append(("Plan contains random_string.suffix", "random_string.suffix" in addresses))
        outputs = plan.get("planned_values", {}).get("outputs", {})
        for name in ("app_name", "app_suffix", "resource_summary"):
            checks.append((f"Plan includes {name} output", name in outputs))
    except (OSError, json.JSONDecodeError) as exc:
        checks.append((f"Plan JSON can be parsed ({exc})", False))
else:
    checks.append(("Saved plan JSON exists", False))

failed = 0
for label, ok in checks:
    print(f"[{'PASS' if ok else 'FAIL'}] {label}")
    if not ok:
        failed += 1
        print("       Hint: check the corresponding TODO in main.tf and the README.")
print(f"\nAssertions: {len(checks) - failed}/{len(checks)} passed")
sys.exit(1 if failed else 0)
