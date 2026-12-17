# Lab 06 — Resource Lifecycle and Changes

## Goal

Understand Terraform's resource lifecycle by observing:
- Initial resource creation.
- In-place updates.
- Replacement when `triggers_replace` changes.
- How to read Terraform plan symbols.

This lab uses Terraform's built-in `terraform_data` resource. No cloud provider or cloud infrastructure is involved.

## Key concepts

Terraform plan symbols:
- `+` create
- `~` update in-place
- `-` destroy
- `-/+` destroy and then create (replacement)
- `+/-` create before destroy (replacement, when lifecycle ordering allows it)

A `terraform_data` resource is useful for learning lifecycle behavior without provisioning an external service.

## Part A — Complete the starter configuration

Complete TODOs in `main.tf`:

1. Require Terraform >= 1.4.0.
2. Declare `terraform_data.demo`.
3. Set `input` to an object with:
   - `app = "catalog"`
   - `version = "1.0"`
4. Set `triggers_replace = ["release-1"]`.
5. Add output `resource_id` referencing `terraform_data.demo.id`.
6. Add output `resource_input` referencing `terraform_data.demo.output`.

## Part B — Run the baseline checks

```bash
terraform fmt -recursive
terraform init
terraform validate
terraform plan
bash test.sh
```

The automated test creates a plan only. It does not apply or destroy anything.

## Part C — Observe an in-place update

After Part B passes, run:

```bash
terraform apply
```

Approve the plan. Then change only the `version` in `input` from `"1.0"` to `"1.1"`.

Run:

```bash
terraform plan
```

Expected: Terraform should show an in-place update (`~`) for `terraform_data.demo`. The resource ID should remain unchanged after applying the update.

Apply the change and inspect:

```bash
terraform apply
terraform state show terraform_data.demo
```

## Part D — Observe replacement

Now change only `triggers_replace` from `["release-1"]` to `["release-2"]`.

Run:

```bash
terraform plan
```

Expected: Terraform should show replacement (`-/+` or equivalent wording indicating destroy and create). This happens because changing `triggers_replace` forces replacement of the `terraform_data` resource.

You may apply this replacement after reviewing the plan.

## Cleanup

If you applied the resource:

```bash
terraform destroy
```

Confirm that the resource is removed.

## Interview questions

1. What does the `~` symbol mean in Terraform plan?
2. What does `-/+` mean?
3. What is the difference between an in-place update and replacement?
4. What is the purpose of `triggers_replace` in `terraform_data`?
5. Why should you always inspect a plan before applying it?

## Acceptance criteria

- Baseline configuration passes `bash test.sh`.
- Baseline plan contains `terraform_data.demo`.
- Outputs reference the resource's ID and output attributes.
- You capture the plan behavior for an input-only update.
- You capture the plan behavior after changing `triggers_replace`.

Do not commit state files, plan files, or generated `.terraform/` contents.
