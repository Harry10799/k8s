# TODO 1: Require Terraform >= 1.4.0 and declare the random provider:
# source = "hashicorp/random"
# version = "~> 3.6"

terraform {
  required_version = ">=1.4.0"
  required_providers {
    random = {
      source  = "hashicorp/random"
      version = "~> 3.6"
    }
  }
}

# TODO 2: Configure the random provider.

provider "random" {

}

# TODO 3: Declare random_pet.demo with:
# length    = 2
# separator = "-"

resource "random_pet" "demo" {
  length    = 2
  separator = "-"
}

# TODO 4: Add output "generated_name" referencing random_pet.demo.id.
output "generated_name" {
  value = random_pet.demo.id
}