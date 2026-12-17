# Lab 05 — Terraform Resource Basics

## Goal

Learn how Terraform declares resources, distinguishes resource arguments from returned attributes, references resources, and understands the desired resource set during planning.

This lab uses HashiCorp's Random provider only. It creates no cloud infrastructure and does not incur cloud charges.

## Prerequisites

- Terraform >= 1.4.0
- Python 3
- Internet access for the first provider initialization

## Tasks

Complete the TODOs in `main.tf`:

1. Require Terraform >= 1.4.0.
2. Declare `hashicorp/random` with version constraint `~> 3.6`.
3. Configure the `random` provider.
4. Declare `random_pet` resource named `app_name` with:
   - `length = 2`
   - `separator = "-"`
5. Declare `random_string` resource named `suffix` with:
   - `length = 4`
   - `special = false`
   - `upper = false`
   - `lower = true`
   - `numeric = true`
6. Add outputs:
   - `app_name` must reference `random_pet.app_name.id`.
   - `app_suffix` must reference `random_string.suffix.result`.
   - `resource_summary` must be an object containing both values, referencing the resources directly.

## Commands

Run from this lab directory:

```bash
terraform fmt -recursive
terraform init
terraform validate
terraform plan
bash test.sh
```

The test script runs formatting, initialization, validation, plan, and individual acceptance assertions. It does **not** run `terraform apply` or `terraform destroy`.

## Acceptance criteria

- Both resource blocks use the exact requested types and local names.
- All requested arguments have the specified values.
- Outputs reference resource attributes, not hard-coded strings.
- The saved plan contains both resource addresses and all three outputs.
- `bash test.sh` ends with `RESULT: SUCCESS`.

## Interview questions

1. What is the difference between a resource type and a resource local name?
2. What is the difference between a resource argument and a resource attribute?
3. How do you reference an attribute from another resource?
4. What does Terraform do when you change an argument in a resource block?
5. Does declaring a resource in `main.tf` immediately create it?

## Important

Do not commit `.terraform/`, state files, plan files, or real secret values. The repository `.gitignore` is configured to exclude generated Terraform artifacts.
