#!/usr/bin/env bash
set -uo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT_DIR"
PASS=0
FAIL=0
DETAILS=()
PLAN_FILE="$ROOT_DIR/.lab03.tfplan"
JSON_FILE="$ROOT_DIR/.lab03-plan.json"

pass() { PASS=$((PASS + 1)); printf '[PASS] %s\n' "$1"; }
fail() { FAIL=$((FAIL + 1)); printf '[FAIL] %s\n' "$1"; DETAILS+=("$1 — $2"); }
cleanup() { rm -f "$PLAN_FILE" "$JSON_FILE"; }
trap cleanup EXIT

printf '\n===========================================\n'
printf ' Terraform Lab 03 — Provider Test Results\n'
printf '===========================================\n'

if ! command -v terraform >/dev/null 2>&1; then
  fail "Terraform CLI installed" "Install Terraform >= 1.4.0 and add it to PATH."
else
  pass "Terraform CLI installed"
  if terraform fmt -check -recursive >/dev/null 2>&1; then pass "Formatting"; else fail "Formatting" "Run terraform fmt -recursive."; fi
  if terraform init -input=false -no-color >/dev/null 2>&1; then
    pass "Provider initialization and download"
    if terraform validate -no-color >/dev/null 2>&1; then
      pass "Configuration validation"
      if terraform plan -input=false -no-color -out="$PLAN_FILE" >/dev/null 2>&1; then
        pass "Plan generation"
        if terraform show -json "$PLAN_FILE" > "$JSON_FILE" 2>/dev/null; then
          pass "Saved plan JSON inspection"
        else
          fail "Saved plan JSON inspection" "Run terraform show -json on the saved plan and inspect the diagnostic."
        fi
      else
        fail "Plan generation" "Run terraform plan for the full diagnostic. Check provider configuration and resource arguments."
      fi
    else
      fail "Configuration validation" "Run terraform validate and fix the reported configuration errors."
    fi
  else
    fail "Provider initialization and download" "Check internet access, provider source hashicorp/random, and the version constraint; then run terraform init."
  fi
fi

if command -v python3 >/dev/null 2>&1; then
  if python3 "$ROOT_DIR/test.py" "$JSON_FILE"; then pass "Lab acceptance assertions"; else fail "Lab acceptance assertions" "Review the failed Python assertions and README requirements."; fi
else
  fail "Python 3 available" "Install Python 3 to run the acceptance assertions."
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
