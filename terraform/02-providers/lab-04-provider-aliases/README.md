# Lab 04 — Provider Aliases and Multiple Configurations

## Scenario

A provider can have more than one configuration in the same Terraform root module. An alias gives each non-default configuration a distinct name. This lab uses two configurations of the Random provider so you can learn the syntax without AWS credentials or cloud charges.

The same pattern is used with AWS providers for multiple regions or accounts, for example `aws.primary` and `aws.secondary`.

## Learning objectives

- Understand the default provider configuration and aliased configurations.
- Configure the same provider more than once.
- Select a provider configuration on a resource with the `provider` meta-argument.
- Understand why provider aliases are useful for multi-region or multi-account deployments.

## Tasks

Complete `main.tf`:

1. Require Terraform >= 1.4.0.
2. Declare `hashicorp/random` with version constraint `~> 3.6`.
3. Configure two Random provider blocks:
   - `provider "random" { alias = "primary" }`
   - `provider "random" { alias = "secondary" }`
4. Declare resource `random_pet.primary`:
   - Set `provider = random.primary`.
   - Set `length = 2`.
   - Set `separator = "-"`.
5. Declare resource `random_pet.secondary`:
   - Set `provider = random.secondary`.
   - Set `length = 3`.
   - Set `separator = "-"`.
6. Add outputs `primary_name` and `secondary_name`, each referencing the matching resource's `.id`.

Do not hardcode generated names.

## Run the lab

```bash
terraform fmt -recursive
terraform init
bash test.sh
```

The test script initializes the provider, validates the configuration, creates a plan, and checks both aliased resources. It does not run apply or destroy.

## Optional manual experiment

```bash
terraform apply
terraform output primary_name
terraform output secondary_name
terraform destroy
```

These are local Random provider resources; they do not create cloud infrastructure.

## AWS connection

In a real AWS multi-region configuration, the shape is conceptually:

```hcl
provider "aws" {
  region = "ap-south-1"
}

provider "aws" {
  alias  = "secondary"
  region = "ap-southeast-1"
}

resource "aws_s3_bucket" "primary" {
  bucket   = "globally-unique-primary-name"
}

resource "aws_s3_bucket" "secondary" {
  provider = aws.secondary
  bucket   = "globally-unique-secondary-name"
}
```

This is an illustration only; do not apply it as written. Bucket names must be globally unique, and actual AWS resources can incur charges.

## Interview questions

1. What is a provider alias?
2. If a provider block has no alias, what is it called?
3. How do you tell a resource to use an aliased provider?
4. Give one real-world use case for provider aliases.
5. What happens if a module needs an aliased provider configuration from its caller?

## Pass criteria

- `bash test.sh` reports `RESULT: SUCCESS`.
- Both resources are explicitly associated with their matching provider aliases.
- You can explain how this pattern maps to multi-region AWS deployments.
