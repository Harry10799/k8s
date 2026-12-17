# TODO 1: Require Terraform >= 1.4.0.
terraform {
  required_version = ">=1.4.0"
}
# TODO 2: Declare terraform_data.demo.
# input must be an object:
#   app     = "catalog"
#   version = "1.0"
#

resource "terraform_data" "demo" {
  input = {
    app     = "catalog"
    version = "1.1"
  }
  triggers_replace = ["release-2"]
}

# triggers_replace must be ["release-1"].

output "resource_id" {
  value = terraform_data.demo.id
}

output "resource_input" {
  value = terraform_data.demo.output
}
# TODO 3: Add output "resource_id" referencing terraform_data.demo.id.

# TODO 4: Add output "resource_input" referencing terraform_data.demo.output.
