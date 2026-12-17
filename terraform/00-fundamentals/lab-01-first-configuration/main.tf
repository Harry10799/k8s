terraform {
  required_version = ">= 1.4.0"
}

resource "terraform_data" "lab" {
  input = "Terraform fundamentals"
}

output "lab_message" {
  value = terraform_data.lab.output
}
