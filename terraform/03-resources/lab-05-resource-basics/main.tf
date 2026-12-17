# TODO 1: Add a terraform block with required_version >= 1.4.0

terraform {
  required_version = ">=1.4.0"

  required_providers {
    random = {
      source  = "hashicorp/random"
      version = "~> 3.6"
    }
  }
}

# TODO 2: Declare hashicorp/random with version constraint ~> 3.6


provider "random" {

}

# TODO 3: Configure the random provider.

# TODO 4: Create random_pet.app_name

resource "random_pet" "app_name" {
  length    = 2
  separator = "-"
}


resource "random_string" "suffix" {
  length  = 4
  special = false
  upper   = false
  lower   = true
  numeric = true
}

# Required arguments: length = 2, separator = "-"

# TODO 5: Create random_string.suffix
# Required arguments:
# length = 4
# special = false
# upper   = false
# lower   = true
# numeric = true

# TODO 6: Add outputs:
# app_name        -> random_pet.app_name.id
# app_suffix      -> random_string.suffix.result
# resource_summary -> object with app_name and app_suffix values


output "app_name" {
  value = random_pet.app_name.id
}

output "app_suffix" {
  value = random_string.suffix.result
}

output "resource_summary" {
  value = {
    app_name   = random_pet.app_name.id
    app_suffix = random_string.suffix.result
  }
}