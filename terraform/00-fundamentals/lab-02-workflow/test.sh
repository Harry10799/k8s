#!/usr/bin/env bash
set -uo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT_DIR"
PASS=0
FAIL=0
DETAILS=()
PLAN_FILE="$ROOT_DIR/.lab02.tfplan"
JSON_FILE="$ROOT_DIR/.lab02-plan.json"

pass() { PASS=$((PASS + 1)); printf '[PASS] %s\n' "$1"; }
fail() { FAIL=$((FAIL + 1)); printf '[FAIL] %s\n' "$1"; DETAILS+=("$1 — $2"); }

cleanup() { rm -f "$PLAN_FILE" "$JSON_FILE"; }
trap cleanup EXIT

printf '\n===========================================\n'
printf ' Terraform Lab 02 — Workflow Test Results\n'
printf '===========================================\n'

if ! command -v terraform >/dev/null 2>&1; then
  fail "Terraform CLI installed" "Install Terraform >= 1.4.0 and add it to PATH."
else
  pass "Terraform CLI installed"
  if terraform fmt -check -recursive >/dev/null 2>&1; then pass "Formatting"; else fail "Formatting" "Run terraform fmt -recursive."; fi
  if terraform init -backend=false -input=false -no-color >/dev/null 2>&1; then
    pass "Initialization"
    if terraform validate -no-color >/dev/null 2>&1; then
      pass "Configuration validation"
      if terraform plan -input=false -no-color -out="$PLAN_FILE" >/dev/null 2>&1; then
        pass "Plan generation"
        if terraform show -json "$PLAN_FILE" > "$JSON_FILE" 2>/dev/null; then
          pass "Saved plan JSON inspection"
        else
          fail "Saved plan JSON inspection" "Run terraform show -json on the saved plan and inspect errors."
        fi
      else
        fail "Plan generation" "Run terraform plan for detailed diagnostics. Complete the TODOs in main.tf."
      fi
    else
      fail "Configuration validation" "Run terraform validate and fix the reported configuration errors."
    fi
  else
    fail "Initialization" "Run terraform init and inspect the diagnostic."
  fi
fi

if command -v python3 >/dev/null 2>&1; then
  if python3 "$ROOT_DIR/test.py" "$JSON_FILE"; then pass "Lab acceptance assertions"; else fail "Lab acceptance assertions" "Review the failed Python assertions and README acceptance criteria."; fi
else
  fail "Python 3 available" "Install Python 3 to run the plan assertions."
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
