#!/usr/bin/env bash
set -uo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT_DIR"

PASS=0
FAIL=0
DETAILS=()

pass() { PASS=$((PASS + 1)); printf '[PASS] %s\n' "$1"; }
fail() { FAIL=$((FAIL + 1)); printf '[FAIL] %s\n' "$1"; DETAILS+=("$1 — $2"); }

printf '\n===========================================\n'
printf ' Terraform Lab 01 — Automated Test Results\n'
printf '===========================================\n'

if ! command -v terraform >/dev/null 2>&1; then
  fail "Terraform CLI available" "Install Terraform 1.4.0 or newer and add it to PATH."
else
  pass "Terraform CLI available"

  VERSION="$(terraform version -json 2>/dev/null | python3 -c 'import json,sys; print(json.load(sys.stdin).get("terraform_version",""))' 2>/dev/null || true)"
  if [[ -n "$VERSION" ]] && python3 - "$VERSION" <<'PY'
import re, sys
v = tuple(map(int, re.match(r"(\d+)\.(\d+)\.(\d+)", sys.argv[1]).groups()))
raise SystemExit(0 if v >= (1,4,0) else 1)
PY
  then pass "Terraform version >= 1.4.0"
  else fail "Terraform version >= 1.4.0" "Detected version: ${VERSION:-unknown}. Upgrade Terraform."; fi

  if terraform fmt -check -recursive >/dev/null 2>&1; then
    pass "Terraform formatting"
  else
    fail "Terraform formatting" "Run: terraform fmt -recursive"
  fi

  if terraform init -backend=false -input=false -no-color >/dev/null 2>&1; then
    pass "Terraform initialization"
  else
    fail "Terraform initialization" "Run terraform init manually and inspect provider/network errors."
  fi

  if terraform validate -no-color >/dev/null 2>&1; then
    pass "Terraform validation"
  else
    fail "Terraform validation" "Run terraform validate for the detailed diagnostic."
  fi

  if terraform plan -input=false -no-color -out="$ROOT_DIR/.lab-test.tfplan" >/dev/null 2>&1; then
    pass "Terraform plan"
  else
    fail "Terraform plan" "Run terraform plan to inspect configuration or provider errors."
  fi
  rm -f "$ROOT_DIR/.lab-test.tfplan"
fi

if python3 "$ROOT_DIR/test.py"; then
  pass "Lab acceptance assertions"
else
  fail "Lab acceptance assertions" "Review the assertion details above and compare with README.md."
fi

printf '\n-------------------------------------------\n'
printf 'Total: %d | Passed: %d | Failed: %d\n' "$((PASS + FAIL))" "$PASS" "$FAIL"
if (( FAIL > 0 )); then
  printf '\nFailure details:\n'
  for item in "${DETAILS[@]}"; do printf ' - %s\n' "$item"; done
  printf '\nRESULT: FAILED\n\n'
  exit 1
fi
printf '\nRESULT: SUCCESS\n\n'
