# TODO 1: Add a terraform block requiring Terraform >= 1.4.0.

terraform {
  required_version = ">=1.4.0"
}

# TODO 2: Declare terraform_data.workflow.
# Its input must be exactly "workflow-lab-v1".
resource "terraform_data" "workflow" {
  input = "workflow-lab-v1"
}


# TODO 3: Add output "workflow_value" that references
# terraform_data.workflow.output.

output "workflow_value" {
  value = terraform_data.workflow.output
}