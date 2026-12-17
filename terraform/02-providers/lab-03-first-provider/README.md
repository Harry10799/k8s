# Lab 03 — Your First Terraform Provider

## Scenario

Terraform itself does not know how to manage every kind of infrastructure. Providers are plugins that teach Terraform how to interact with an API or service. In this lab, use HashiCorp's local `random` provider so you can learn provider configuration without creating cloud infrastructure or incurring AWS charges.

## Learning objectives

- Understand why Terraform needs providers.
- Declare a provider source and version constraint in `required_providers`.
- Configure a provider.
- Use a resource supplied by a provider.
- Understand the role of `.terraform.lock.hcl`.

## Tasks

Complete `main.tf`:

1. Require Terraform version 1.4.0 or newer.
2. In `required_providers`, declare provider local name `random`, source `hashicorp/random`, version constraint `~> 3.6`.
3. Configure the `random` provider.
4. Declare `random_pet.demo` with `length = 2` and `separator = "-"`.
5. Add output `generated_name` that references `random_pet.demo.id`.

Do not hardcode the generated name in the output.

## Run the lab

From this directory:

```bash
terraform fmt -recursive
terraform init
./test.sh
```

The first `terraform init` downloads the Random provider plugin. Internet access is required. Terraform records the selected provider version and checksums in `.terraform.lock.hcl`; commit that lock file to version control.

The test script runs init, validate, plan, and static/plan assertions. It does not run `apply` or `destroy`.

## Optional manual experiment

After tests pass, you can try:

```bash
terraform apply
terraform output generated_name
terraform apply
terraform output generated_name
terraform destroy
```

The random provider generates a name and stores its result in state. A second apply without configuration changes should not generate a new name. Destroy removes the managed random resource from state; it does not create or delete cloud infrastructure.

## Questions

1. Why does Terraform need a provider?
2. What is the difference between the local provider name `random` and the source address `hashicorp/random`?
3. What does the version constraint `~> 3.6` allow?
4. What is the purpose of `.terraform.lock.hcl`? Is it the same as the state file?
5. Why should provider versions be constrained in team projects?

## Pass criteria

- `./test.sh` reports `RESULT: SUCCESS`.
- You can explain provider source, version constraint, configuration, and lock file.
- You can identify which resource in this lab belongs to the Random provider.
