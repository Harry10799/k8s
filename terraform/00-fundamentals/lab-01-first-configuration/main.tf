terraform {
  required_version = ">= 1.4.0"

  required_providers {
    terraform = {
      source  = "hashicorp/terraform"
      version = "~> 1.0"
    }
  }
}

resource "terraform_data" "lab" {
  input = "Terraform fundamentals"
}

output "lab_message" {
  value = terraform_data.lab.output
}
