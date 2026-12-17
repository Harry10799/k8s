# Lab 02 — Terraform Workflow: Init, Plan, Apply, Destroy

## Scenario

You are reviewing a small infrastructure change before it is applied. Your job is to prepare a valid plan and prove that the proposed change matches the request. This lab uses Terraform's built-in `terraform_data` resource, so it does not create AWS resources or incur cloud charges.

## Learning objectives

- Explain what `init`, `fmt`, `validate`, `plan`, `apply`, `show`, and `destroy` do.
- Understand that `plan` previews changes while `apply` executes them.
- Read a saved plan and inspect its JSON representation.
- Run an automated acceptance test without allowing the test runner to apply or destroy anything.

## Task

Complete `main.tf` to meet all requirements:

1. Require Terraform version 1.4.0 or newer.
2. Declare `terraform_data.workflow`.
3. Set its `input` to exactly `workflow-lab-v1`.
4. Declare output `workflow_value` referencing `terraform_data.workflow.output`.

## Run the lab

```bash
terraform fmt -recursive
./test.sh
```

The test runner initializes the directory, validates the configuration, creates a saved plan, converts the plan to JSON, and checks the requested resource and output. It NEVER runs `apply` or `destroy`.

If tests pass, inspect and apply manually:

```bash
terraform plan
terraform apply
terraform show
terraform output workflow_value
terraform destroy
```

Read the plan carefully before confirming apply or destroy.

## Questions to answer

1. Does `terraform init` create infrastructure?
2. Does `terraform plan` change real infrastructure?
3. What is the difference between `terraform plan -out=plan.tfplan` and a normal plan?
4. Why should you inspect a plan before applying?
5. What does Terraform store in its state after apply?

## Pass criteria

All automated checks pass, you can explain the command sequence, and you have manually inspected the apply and destroy plans.
