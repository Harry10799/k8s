#!/usr/bin/env python3
"""Static acceptance checks for Terraform fundamentals lab 01."""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parent
files = {p.name: p.read_text(encoding="utf-8") for p in root.glob("*.tf")}
source = "\n".join(files.values())
checks = [
    ("Terraform version constraint", bool(re.search(r'required_version\s*=\s*">=\s*1\.4\.0"', source))),
    ("Terraform provider declared", 'source  = "hashicorp/terraform"' in source),
    ("terraform_data.lab resource declared", bool(re.search(r'resource\s+"terraform_data"\s+"lab"\s*{', source))),
    ("Required resource input configured", 'input = "Terraform fundamentals"' in source),
    ("lab_message output declared", bool(re.search(r'output\s+"lab_message"\s*{', source))),
    ("Output references resource result", "terraform_data.lab.output" in source),
]

failed = 0
for label, ok in checks:
    print(f"[{'PASS' if ok else 'FAIL'}] {label}")
    if not ok:
        failed += 1
        print(f"       Expected: {label}. Check main.tf and the lab README.")

print(f"\nStatic assertions: {len(checks) - failed}/{len(checks)} passed")
sys.exit(1 if failed else 0)
