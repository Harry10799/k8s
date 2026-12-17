# Lab 01 — First Terraform Configuration

## Goal

Understand the Terraform configuration lifecycle and create a small local Terraform configuration using the built-in `terraform_data` resource. No AWS account or billable infrastructure is required.

## Concepts

- `.tf` configuration files
- `terraform init`
- `terraform fmt`
- `terraform validate`
- `terraform plan`
- `terraform apply`
- `terraform output`
- `terraform destroy`

## Your tasks

1. Declare the Terraform CLI requirement: Terraform 1.4.0 or newer.
2. Declare the `hashicorp/terraform` provider requirement.
3. Configure a `terraform_data` resource named `lab`.
4. Give the resource an input value of `Terraform fundamentals`.
5. Add an output named `lab_message` that returns the resource output value.
6. Run the test suite and make every check pass.
7. Inspect the plan before applying.
8. Apply the configuration, verify the output, then destroy the local resource.

## Acceptance criteria

- Terraform configuration is formatted.
- Initialization succeeds.
- Validation succeeds.
- The expected resource and output exist.
- The plan contains the expected resource.
- Tests do not apply or destroy resources automatically.

## Commands

```bash
terraform fmt -recursive
./test.sh
terraform plan
terraform apply
terraform output lab_message
terraform destroy
```

## Test behavior

`./test.sh` performs static checks plus Terraform init/validate/plan checks. It prints each result and exits with code 1 if any assertion fails. It does not run apply or destroy.

## Troubleshooting

- **Provider initialization fails:** check network access and provider registry availability.
- **Unsupported argument:** compare your resource arguments with the lab requirements.
- **Missing output:** check the output block name and expression.
- **Plan shows no changes:** confirm the resource is declared and not already present in state.

## Cleanup

After reviewing the plan, run `terraform destroy` yourself. Confirm the destroy plan before approving it.
